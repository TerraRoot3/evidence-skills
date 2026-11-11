"""Public-source retrieval and version checks."""
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

NCBI = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
CASE = Path(__file__).resolve().parents[1] / "examples" / "nhanes"


def fetch(url, *, max_bytes=12_000_000):
    for attempt in range(3):
        try:
            request = Request(url, headers={"User-Agent": "EvidenceSkills/0.1 (github.com/TerraRoot3/evidence-skills)"})
            with urlopen(request, timeout=40) as response:
                body = response.read(max_bytes + 1)
            if len(body) > max_bytes:
                raise ValueError(f"Response exceeds size limit: {url}")
            return body
        except (URLError, TimeoutError) as error:
            if isinstance(error, HTTPError) and error.code not in (429, 500, 502, 503, 504):
                raise
            if attempt == 2:
                raise
            sleep(2 ** attempt)


def ncbi(method, **params):
    return fetch(NCBI + method + ".fcgi?" + urlencode({"db": "pubmed", "tool": "evidence_skills", **params}))


def pubmed(query, limit=15):
    search = json.loads(ncbi("esearch", term=query, retmode="json", retmax=limit))["esearchresult"]
    ids = search["idlist"]
    records = []
    if ids:
        sleep(0.4)
        xml = ET.fromstring(ncbi("efetch", id=",".join(ids), retmode="xml"))
        for article in xml.findall(".//PubmedArticle"):
            source = article.find("MedlineCitation/Article")
            pmid = article.findtext("MedlineCitation/PMID")
            ids_by_type = {i.get("IdType"): i.text for i in article.findall("PubmedData/ArticleIdList/ArticleId")}
            first = source.find("AuthorList/Author")
            year = source.findtext("Journal/JournalIssue/PubDate/Year")
            records.append({
                "pmid": pmid, "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                "title": "".join(source.find("ArticleTitle").itertext()),
                "first_author": (first.findtext("LastName") or first.findtext("CollectiveName")) if first is not None else None,
                "journal": source.findtext("Journal/Title"), "year": year,
                "doi": ids_by_type.get("doi"), "pmcid": ids_by_type.get("pmc"),
                "access": "abstract_available" if source.findall("Abstract/AbstractText") else "metadata_only",
            })
        if {row["pmid"] for row in records} != set(ids):
            raise ValueError("The fetched PubMed records do not match the search IDs")
    return {"source": "PubMed E-utilities", "query": query, "hits": int(search["count"]), "records": records}


def trials(query, limit=10):
    params = urlencode({"query.term": query, "pageSize": limit, "countTotal": "true"})
    url = "https://clinicaltrials.gov/api/v2/studies?" + params
    response = json.loads(fetch(url))
    studies = []
    for study in response.get("studies", []):
        protocol = study["protocolSection"]
        identity = protocol["identificationModule"]
        nct = identity["nctId"]
        studies.append({
            "nct_id": nct, "title": identity["briefTitle"],
            "status": protocol["statusModule"]["overallStatus"],
            "primary_outcomes": protocol.get("outcomesModule", {}).get("primaryOutcomes", []),
            "results_posted": study.get("hasResults", False), "url": f"https://clinicaltrials.gov/study/{nct}",
        })
    return {"source": url, "hits": response["totalCount"], "studies": studies}


def open_full_text(pmcid):
    if not pmcid.startswith("PMC") or not pmcid[3:].isascii() or not pmcid[3:].isdigit():
        raise ValueError("Supply a valid PMCID, e.g. PMC11955176")
    root = ET.fromstring(ncbi("efetch", db="pmc", id=pmcid[3:], retmode="xml"))
    articles = root.findall("./article")
    if len(articles) != 1:
        raise ValueError("PMC did not return a single full-text article")
    article = articles[0]
    identifiers = article.findall("./front/article-meta/article-id")
    if not any(i.get("pub-id-type") == "pmcid" and i.text == pmcid for i in identifiers):
        raise ValueError("Full-text response has a different identifier")
    if article.find("./body") is None:
        raise ValueError("Full-text response is missing article body")
    if article.find("./front/article-meta/permissions/license") is None:
        raise ValueError("The full-text response has no explicit license")
    return ET.tostring(article, encoding="utf-8", xml_declaration=True)


def raw_data(directory):
    directory.mkdir(parents=True, exist_ok=True)
    sources = json.loads((CASE / "sources.json").read_text())["files"]
    for entry in sources:
        path = directory / entry["filename"]

        def verified(body):
            return len(body) == entry["size_bytes"] and hashlib.sha256(body).hexdigest() == entry["sha256"]

        if path.is_file():
            if not verified(path.read_bytes()):
                raise ValueError(f"CDC file does not match the frozen source: {path}")
            continue
        body = fetch(entry["xpt_url"], max_bytes=entry["size_bytes"])
        if not verified(body):
            raise ValueError(f"CDC file does not match the frozen source: {entry['filename']}")
        with NamedTemporaryFile(dir=directory, delete=False) as handle:
            temp = Path(handle.name)
            try:
                handle.write(body)
                handle.close()
                temp.replace(path)
            finally:
                temp.unlink(missing_ok=True)
        print(f"Verified {path.name}", flush=True)
    return sources
