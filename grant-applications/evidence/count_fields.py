#!/usr/bin/env python3
"""Count how many of TAG's grant application forms ask for each GM-1 field.

    python3 evidence/count_fields.py                  # markdown table to stdout
    python3 evidence/count_fields.py --samples "Mission statement" [-n 15]

Reads two files from TAG's grantform-similarity repo, copied into evidence/data/:
    task_1.csv                          question text, context, and an identifier
    for_release_sanitized_content.csv   anonymized form -> identifiers

A form "asks for" a field when at least one of its questions matches the field's pattern
and not its exclusion. Patterns are keyword matches on the question text, plus its left
context when that context is short (a section header or label such as "Executive
Director"). They are approximate: use --samples to read what a pattern caught before
relying on a number.

Each field also says what the backpack can do with it:
    fills      the same answer for every funder
    drafts     organization-level content helps, but the question is often about the project
    needs you  specific to one application
"""

import argparse
import collections
import csv
import random
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
FULLER_FORM = 20  # questions; smaller "forms" in the release look like fragments

# (backpack section, role, field, pattern, exclusion or None)
FIELDS = [
    ("Identity", "fills", "Organization name",
     r"\b(legal|organi[sz]ation'?s?|organisation'?s?|agency|applicant|charity)\s+name\b|name of (your |the )?(organi[sz]ation|organisation|agency|applicant)",
     r"fiscal|sponsor|agent"),
    ("Identity", "fills", "Tax ID / registration number",
     r"\bEIN\b|tax[- ]?id|employer identification|federal (tax )?id|tax identification|charity (number|registration)|registration number|registered charity|business number",
     r"sponsor|fiscal agent"),
    ("Identity", "fills", "Legal / tax-exempt status",
     r"501\s*\(?c\)?\s*\(?3\)?|tax[- ]exempt|legal status|irs status|public charity|charitable status|nonprofit status|legal structure",
     None),
    ("Identity", "fills", "Address",
     r"(mailing|street|physical|postal|office|organi[sz]ation'?s?|organisation'?s?|agency|primary|headquarters|business|applicant'?s?)\s+address\b|address line|^\W*(\w+\s+){0,3}address\W*$|name,? (and )?address|address,? (city|phone)",
     r"e-?mail address|web ?site address|fiscal|sponsor|agent"),
    ("Identity", "fills", "Website",
     r"web ?site|\burl\b|web address",
     None),
    ("Identity", "fills", "Year founded / history",
     r"(year|date)\s+(founded|established|incorporated|of (incorporation|founding|establishment))|founded in|when was (your|the) organi[sz]ation (founded|established|incorporated)|history of (your|the) organi[sz]ation|organi[sz]ation(al)?'?s? history",
     None),
    ("Identity", "fills", "Other listings (UEI/DUNS, Candid/GuideStar)",
     r"\bDUNS\b|\bUEI\b|guidestar|\bcandid\b|charity navigator|sam\.gov",
     None),
    ("Identity", "fills", "Social media",
     r"social media|facebook|twitter|instagram|linkedin",
     None),
    ("People", "fills", "Contact person (name, email, phone)",
     r"\bcontact\b|e-?mail|phone|telephone",
     r"(prior|previous|any) contact|contact(ed)? (with|the) (foundation|us)|sanction"),
    ("People", "fills", "Executive director / CEO",
     r"executive director|\bCEO\b|chief executive",
     None),
    ("People", "fills", "Staff counts",
     r"(number|#|how many)\s+(of\s+)?(full[- ]time\s+|part[- ]time\s+|paid\s+)?(staff|employees|FTEs?)\b|\bFTEs?\b|full[- ]time (staff|employees|equivalent)|part[- ]time (staff|employees)|staff size",
     None),
    ("People", "fills", "Staff demographics",
     r"(staff|employees|leadership|team)[^.?]{0,80}(demographic|race|ethnic|gender|people of color|BIPOC)|(demographic|race|ethnic|gender)[^.?]{0,60}(staff|employees|leadership)",
     None),
    ("People", "drafts", "Key staff bios / resumes",
     r"\bbio(graph(y|ies))?s?\b|r[ée]sum[ée]s?\b|\bCVs?\b|key (staff|personnel)|qualifications of",
     None),
    ("What we do", "fills", "Mission statement",
     r"mission statement|(your|organi[sz]ation'?s?|organisation'?s?|agency'?s?) mission\b|mission (and|&) (vision|background|history|purpose)|what is the mission|^\W*mission\W*$",
     r"align|further (your|the|our) mission"),
    ("What we do", "fills", "Programs and services",
     r"(describe|description of|summary of|overview of|list)[^.?]{0,50}(programs?|services|activities)\b|current programs|programs? and services|core programs",
     None),
    ("What we do", "drafts", "Geography served",
     r"geograph|service area|catchment|count(y|ies)|region(s)? (served|you serve)|where (do you|does your organi[sz]ation|will) (work|operate|serve)|location(s)? (served|of (services|programs))|zip code|neighbou?rhoods?",
     None),
    ("What we do", "drafts", "Populations served",
     r"population(s)? (served|you serve|that you serve|of focus)|who (do you|does your organi[sz]ation|will (you|the project)) serve|target (population|audience|group)|beneficiar|constituen|communit(y|ies) (you|we) serve|people served|served population",
     None),
    ("What we do", "drafts", "Need or problem addressed",
     r"statement of need|need statement|(describe|what is) the (need|problem|issue|challenge)|community need|(need|problem|issue|challenge)s?[^.?]{0,40}(address|solve|tackle)",
     None),
    ("What we do", "drafts", "Equity / DEI",
     r"\bequit(y|able)\b|diversity|inclusi(on|ve)|\bDEIA?\b|anti-?racis|racial justice",
     None),
    ("What we do", "fills", "Theory of change / logic model",
     r"theory of change|logic model|theory of action",
     None),
    ("Board", "fills", "Board members / list",
     r"board (of (directors|trustees)|members?|list|roster|composition)|list (of )?(your )?(board|trustees|directors)|\btrustees\b|governing body",
     None),
    ("Board", "fills", "Board size",
     r"(number|#|how many)[^.?]{0,30}(board|trustees|directors)|board size",
     None),
    ("Board", "fills", "Board demographics",
     r"board[^.?]{0,80}(demographic|race|ethnic|gender|people of color|BIPOC)|(demographic|race|ethnic|gender)[^.?]{0,60}board",
     None),
    ("Board", "fills", "Board giving",
     r"board[^.?]{0,40}(giving|contribut|donat|\bgive\b|financial support|participation)",
     None),
    ("Money", "fills", "Organization operating budget",
     r"(operating|organi[sz]ation(al)?|organisation(al)?|annual|agency)\s+budget|budget (for|of) (the|your) (organi[sz]ation|agency)|organi[sz]ation'?s budget",
     r"project|program"),
    ("Money", "drafts", "Revenue / income",
     r"revenue|\bincome\b",
     r"low[- ]income|income (level|status|bracket|range)|household income|moderate[- ]income"),
    ("Money", "drafts", "Funding sources / other funders",
     r"other funders|sources of (funding|support|revenue|income)|funding sources|(list|name)[^.?]{0,30}(funders|donors|gifts|grants received)|major (donors|funders)|top (funders|donors)|funding from",
     None),
    ("Money", "drafts", "Expenses",
     r"expense|expenditure",
     None),
    ("Money", "fills", "Fiscal year",
     r"fiscal year|financial year|\bFY\b",
     None),
    ("Money", "fills", "Audit / financial statements / 990",
     r"\baudit|financial statements?|balance sheet|statement of (financial position|activities)|\b990\b|income statement|profit and loss|\bP&L\b",
     None),
    ("Money", "fills", "Reserves / cash on hand",
     r"\breserves?\b|months of (operating )?(cash|expenses)|cash on hand|liquidity",
     None),
    ("Money", "fills", "Fiscal sponsor",
     r"fiscal(ly)? spons|fiscal agent",
     None),
    ("Money", "fills", "Prior grants from this funder",
     r"(previous|prior|past)(ly)?[^.?]{0,30}(funded|grants?|support|funding|applied|received)[^.?]{0,30}(foundation|fund\b|us\b)|received (funding|a grant|support) from (the|this|our) (foundation|fund)|grant history",
     None),
    ("Results", "drafts", "Number of people served",
     r"(number|#|how many)[^.?]{0,40}(served|clients|participants|people|individuals|beneficiaries|students|youth|families|households)|(people|individuals|clients|participants) served|served annually|unduplicated",
     None),
    ("Results", "drafts", "Demographics of people served",
     r"(race|ethnic|gender|\bage\b|income|disabilit|veteran|lgbt|sexual orientation|immigra)[^.?]{0,80}(served|participants|clients|beneficiaries|population|communit)|(served|participants|clients|beneficiaries|population)[^.?]{0,80}(race|ethnic|gender|age group|income level|disabilit)",
     None),
    ("Results", "fills", "Past results / accomplishments",
     r"(accomplishments?|achievements?|successes|results|outcomes)[^.?]{0,40}(past|last|previous|prior|to date|recent)|(past|last|previous|prior|recent)[^.?]{0,30}(accomplishments?|achievements?|results|successes|outcomes)",
     None),
    ("Results", "drafts", "Evaluation / how success is measured",
     r"evaluat|\bmeasur|indicators?\b|metrics?\b|track (progress|outcomes)|assess (progress|impact|success)|data (you )?collect",
     None),
    ("Partners", "drafts", "Partners / collaborators",
     r"partner|collaborat|coalition|allian",
     None),
    ("Partners", "fills", "Volunteers",
     r"volunteer",
     None),
    ("Policies and documents", "fills", "Nondiscrimination policy",
     r"discriminat",
     None),
    ("Policies and documents", "fills", "Other policies (conflict of interest, data security, ...)",
     r"conflict of interest|whistle-?blow|document retention|code of conduct|harass|safeguarding|data (security|protection|privacy)|privacy policy",
     None),
    ("Policies and documents", "fills", "Determination letter / W-9",
     r"determination letter|irs letter|proof of (tax[- ]exempt|charitable|nonprofit) status|\bW-?9\b",
     None),
    ("Policies and documents", "fills", "Annual report",
     r"annual report",
     None),
    ("Request", "needs you", "Amount requested",
     r"amount (requested|of (the |this )?(request|grant|funding)|you are requesting|being requested)|request(ed)? amount|how much (are you|funding|money)|grant amount|funding request",
     None),
    ("Request", "needs you", "Project / grant budget and use of funds",
     r"(project|program|proposal|grant|request) budget|budget (for|of) (the|this|your) (project|program|proposal|grant)|itemi[sz]ed|budget (narrative|justification)|use of (the )?(funds|grant)|how (will|would) (the|these|this) (funds|grant|money) be (used|spent)",
     None),
    ("Request", "needs you", "Project timeline / dates",
     r"time ?line|start date|end date|grant period|project period|duration",
     None),
    ("Request", "needs you", "How did you hear about us",
     r"how did you (hear|learn)|hear about|referred",
     None),
    ("Request", "needs you", "Signature / attestation",
     r"signature|\bsigned\b|certif(y|ication)|attest|i agree|acknowledg",
     None),
]


def load():
    """Questions as {identifier: text to match}, and {form_hash: set of identifiers}."""
    questions = {}
    with open(DATA / "task_1.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            text = row["question"]
            if len(row["left_context"].split()) <= 12:
                text = row["left_context"] + " " + text
            questions[row["identifier"]] = " ".join(text.split())
    forms = collections.defaultdict(set)
    with open(DATA / "for_release_sanitized_content.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["field_index"] in questions:
                forms[row["form_hash"]].add(row["field_index"])
    return questions, forms


def matches(pattern, exclusion, questions):
    include = re.compile(pattern, re.IGNORECASE)
    exclude = re.compile(exclusion, re.IGNORECASE) if exclusion else None
    return {qid for qid, text in questions.items()
            if include.search(text) and not (exclude and exclude.search(text))}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--samples", metavar="FIELD", help="print random matching questions for a field")
    ap.add_argument("-n", type=int, default=12, help="number of samples (default 12)")
    args = ap.parse_args()

    questions, forms = load()
    qid_form = {qid: form for form, qids in forms.items() for qid in qids}
    fuller = {form for form, qids in forms.items() if len(qids) >= FULLER_FORM}

    if args.samples:
        _, _, _, pattern, exclusion = next(f for f in FIELDS if f[2] == args.samples)
        hits = sorted(matches(pattern, exclusion, questions))
        random.Random(0).shuffle(hits)
        for qid in hits[:args.n]:
            print(f"- [{qid_form.get(qid, '?')[:6]}] {questions[qid][:220]}")
        print(f"\n{len(hits)} matching questions")
        return

    print(f"Forms: {len(forms)} ({len(fuller)} with {FULLER_FORM}+ questions) · "
          f"questions: {len(questions)}\n")
    print(f"| Section | Field | Backpack | Forms asking (of {len(forms)}) | Share | "
          f"Share of {len(fuller)} fuller forms | Questions |")
    print("|---|---|---|---|---|---|---|")
    for section, role, name, pattern, exclusion in FIELDS:
        hits = matches(pattern, exclusion, questions)
        asking = {qid_form[q] for q in hits if q in qid_form}
        print(f"| {section} | {name} | {role} | {len(asking)} | {len(asking) / len(forms):.0%} | "
              f"{len(asking & fuller) / len(fuller):.0%} | {len(hits)} |")


if __name__ == "__main__":
    main()
