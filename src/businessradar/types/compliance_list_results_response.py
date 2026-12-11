# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import date, datetime
from typing_extensions import Literal

from .._models import BaseModel
from .compliance_entity_retrieve import ComplianceEntityRetrieve

__all__ = ["ComplianceListResultsResponse", "Address", "Alias", "Identifier", "Source", "Tag"]


class Address(BaseModel):
    """Compliance entity result address."""

    city: Optional[str] = None

    country: Optional[
        Literal[
            "AF",
            "AX",
            "AL",
            "DZ",
            "AS",
            "AD",
            "AO",
            "AI",
            "AQ",
            "AG",
            "AR",
            "AM",
            "AW",
            "AU",
            "AT",
            "AZ",
            "BS",
            "BH",
            "BD",
            "BB",
            "BY",
            "BE",
            "BZ",
            "BJ",
            "BM",
            "BT",
            "BO",
            "BQ",
            "BA",
            "BW",
            "BV",
            "BR",
            "IO",
            "BN",
            "BG",
            "BF",
            "BI",
            "CV",
            "KH",
            "CM",
            "CA",
            "KY",
            "CF",
            "TD",
            "CL",
            "CN",
            "CX",
            "CC",
            "CO",
            "KM",
            "CG",
            "CD",
            "CK",
            "CR",
            "CI",
            "HR",
            "CU",
            "CW",
            "CY",
            "CZ",
            "DK",
            "DJ",
            "DM",
            "DO",
            "EC",
            "EG",
            "SV",
            "GQ",
            "ER",
            "EE",
            "SZ",
            "ET",
            "FK",
            "FO",
            "FJ",
            "FI",
            "FR",
            "GF",
            "PF",
            "TF",
            "GA",
            "GM",
            "GE",
            "DE",
            "GH",
            "GI",
            "GR",
            "GL",
            "GD",
            "GP",
            "GU",
            "GT",
            "GG",
            "GN",
            "GW",
            "GY",
            "HT",
            "HM",
            "VA",
            "HN",
            "HK",
            "HU",
            "IS",
            "IN",
            "ID",
            "IR",
            "IQ",
            "IE",
            "IM",
            "IL",
            "IT",
            "JM",
            "JP",
            "JE",
            "JO",
            "KZ",
            "KE",
            "KI",
            "KP",
            "KR",
            "XK",
            "KW",
            "KG",
            "LA",
            "LV",
            "LB",
            "LS",
            "LR",
            "LY",
            "LI",
            "LT",
            "LU",
            "MO",
            "MG",
            "MW",
            "MY",
            "MV",
            "ML",
            "MT",
            "MH",
            "MQ",
            "MR",
            "MU",
            "YT",
            "MX",
            "FM",
            "MD",
            "MC",
            "MN",
            "ME",
            "MS",
            "MA",
            "MZ",
            "MM",
            "NA",
            "NR",
            "NP",
            "NL",
            "NC",
            "NZ",
            "NI",
            "NE",
            "NG",
            "NU",
            "NF",
            "MK",
            "MP",
            "NO",
            "OM",
            "PK",
            "PW",
            "PS",
            "PA",
            "PG",
            "PY",
            "PE",
            "PH",
            "PN",
            "PL",
            "PT",
            "PR",
            "QA",
            "RE",
            "RO",
            "RU",
            "RW",
            "BL",
            "SH",
            "KN",
            "LC",
            "MF",
            "PM",
            "VC",
            "WS",
            "SM",
            "ST",
            "SA",
            "SN",
            "RS",
            "SC",
            "SL",
            "SG",
            "SX",
            "SK",
            "SI",
            "SB",
            "SO",
            "ZA",
            "GS",
            "SS",
            "ES",
            "LK",
            "SD",
            "SR",
            "SJ",
            "SE",
            "CH",
            "SY",
            "TW",
            "TJ",
            "TZ",
            "TH",
            "TL",
            "TG",
            "TK",
            "TO",
            "TT",
            "TN",
            "TR",
            "TM",
            "TC",
            "TV",
            "UG",
            "UA",
            "AE",
            "GB",
            "UM",
            "US",
            "UY",
            "UZ",
            "VU",
            "VE",
            "VN",
            "VG",
            "VI",
            "WF",
            "EH",
            "YE",
            "ZM",
            "ZW",
            "",
        ]
    ] = None

    postal_code: Optional[str] = None

    street: Optional[str] = None


class Alias(BaseModel):
    name: str

    type: Optional[str] = None


class Identifier(BaseModel):
    country: Optional[str] = None

    type: Optional[str] = None

    value: str


class Source(BaseModel):
    """Compliance entity result source."""

    attributes: Optional[object] = None
    """Provider-specific listing facts."""

    authority: Optional[str] = None

    delisted_at: Optional[date] = None

    description: Optional[str] = None

    document: Optional[str] = None

    domain: Optional[str] = None

    jurisdiction_country: Optional[
        Literal[
            "AF",
            "AX",
            "AL",
            "DZ",
            "AS",
            "AD",
            "AO",
            "AI",
            "AQ",
            "AG",
            "AR",
            "AM",
            "AW",
            "AU",
            "AT",
            "AZ",
            "BS",
            "BH",
            "BD",
            "BB",
            "BY",
            "BE",
            "BZ",
            "BJ",
            "BM",
            "BT",
            "BO",
            "BQ",
            "BA",
            "BW",
            "BV",
            "BR",
            "IO",
            "BN",
            "BG",
            "BF",
            "BI",
            "CV",
            "KH",
            "CM",
            "CA",
            "KY",
            "CF",
            "TD",
            "CL",
            "CN",
            "CX",
            "CC",
            "CO",
            "KM",
            "CG",
            "CD",
            "CK",
            "CR",
            "CI",
            "HR",
            "CU",
            "CW",
            "CY",
            "CZ",
            "DK",
            "DJ",
            "DM",
            "DO",
            "EC",
            "EG",
            "SV",
            "GQ",
            "ER",
            "EE",
            "SZ",
            "ET",
            "FK",
            "FO",
            "FJ",
            "FI",
            "FR",
            "GF",
            "PF",
            "TF",
            "GA",
            "GM",
            "GE",
            "DE",
            "GH",
            "GI",
            "GR",
            "GL",
            "GD",
            "GP",
            "GU",
            "GT",
            "GG",
            "GN",
            "GW",
            "GY",
            "HT",
            "HM",
            "VA",
            "HN",
            "HK",
            "HU",
            "IS",
            "IN",
            "ID",
            "IR",
            "IQ",
            "IE",
            "IM",
            "IL",
            "IT",
            "JM",
            "JP",
            "JE",
            "JO",
            "KZ",
            "KE",
            "KI",
            "KP",
            "KR",
            "XK",
            "KW",
            "KG",
            "LA",
            "LV",
            "LB",
            "LS",
            "LR",
            "LY",
            "LI",
            "LT",
            "LU",
            "MO",
            "MG",
            "MW",
            "MY",
            "MV",
            "ML",
            "MT",
            "MH",
            "MQ",
            "MR",
            "MU",
            "YT",
            "MX",
            "FM",
            "MD",
            "MC",
            "MN",
            "ME",
            "MS",
            "MA",
            "MZ",
            "MM",
            "NA",
            "NR",
            "NP",
            "NL",
            "NC",
            "NZ",
            "NI",
            "NE",
            "NG",
            "NU",
            "NF",
            "MK",
            "MP",
            "NO",
            "OM",
            "PK",
            "PW",
            "PS",
            "PA",
            "PG",
            "PY",
            "PE",
            "PH",
            "PN",
            "PL",
            "PT",
            "PR",
            "QA",
            "RE",
            "RO",
            "RU",
            "RW",
            "BL",
            "SH",
            "KN",
            "LC",
            "MF",
            "PM",
            "VC",
            "WS",
            "SM",
            "ST",
            "SA",
            "SN",
            "RS",
            "SC",
            "SL",
            "SG",
            "SX",
            "SK",
            "SI",
            "SB",
            "SO",
            "ZA",
            "GS",
            "SS",
            "ES",
            "LK",
            "SD",
            "SR",
            "SJ",
            "SE",
            "CH",
            "SY",
            "TW",
            "TJ",
            "TZ",
            "TH",
            "TL",
            "TG",
            "TK",
            "TO",
            "TT",
            "TN",
            "TR",
            "TM",
            "TC",
            "TV",
            "UG",
            "UA",
            "AE",
            "GB",
            "UM",
            "US",
            "UY",
            "UZ",
            "VU",
            "VE",
            "VN",
            "VG",
            "VI",
            "WF",
            "EH",
            "YE",
            "ZM",
            "ZW",
            "",
        ]
    ] = None

    provider_listing_id: Optional[str] = None

    provider_name: Optional[str] = None

    publication_date: Optional[date] = None

    source_url: Optional[str] = None

    status: Optional[Literal["ACTIVE", "INACTIVE", "UNKNOWN", ""]] = None

    title: Optional[str] = None

    url: Optional[str] = None


class Tag(BaseModel):
    """Compliance entity result tag."""

    tag: str


class ComplianceListResultsResponse(BaseModel):
    """Compliance entity result."""

    addresses: List[Address]

    aliases: Optional[List[Alias]] = None

    automated_false_positive_rating: Optional[str] = None

    automated_false_positive_rating_comments: Optional[str] = None

    cluster_id: Optional[str] = None
    """
    Opaque group key from the Compliance API: results sharing the same cluster_id
    form one best-effort semantic similarity group within the same screened subject.
    Not an identifier of any other result (not an external_id). Null when ungrouped
    or not adverse media.
    """

    created_at: datetime

    display_title: str
    """Listed name for registry hits, headline for news results."""

    entity: ComplianceEntityRetrieve

    external_id: str

    identifiers: Optional[List[Identifier]] = None

    is_cluster_head: bool
    """
    True for the one representative result per similarity group, plus all ungrouped
    results. `true` gives a condensed, deduplicated reading view, not a complete
    screening set — use the unfiltered list for screening.
    """

    matched_keyword: Optional[str] = None
    """
    Adverse media keyword this hit was found on (lowercase): the first keyword the
    compliance API highlighted in the title, else the snippet. Null for
    non-adverse-media results and for hits without a highlighted keyword (e.g.
    enforcement and ICIJ sources).
    """

    name: str

    pep_roles: Optional[List[str]] = None

    result_type: Literal["sanction", "pep", "adverse_media", "enforcement", "govt_owned"]
    """
    - `sanction` - Sanction
    - `pep` - Politically Exposed Person
    - `adverse_media` - Adverse media
    - `enforcement` - Enforcement
    - `govt_owned` - Government owned
    """

    sources: List[Source]

    structured: Optional[object] = None
    """Deprecated, always null: use the typed result fields and sources[].attributes."""

    tags: List[Tag]

    birth_date: Optional[date] = None

    birth_place: Optional[str] = None

    confidence: Optional[float] = None

    country: Optional[
        Literal[
            "AF",
            "AX",
            "AL",
            "DZ",
            "AS",
            "AD",
            "AO",
            "AI",
            "AQ",
            "AG",
            "AR",
            "AM",
            "AW",
            "AU",
            "AT",
            "AZ",
            "BS",
            "BH",
            "BD",
            "BB",
            "BY",
            "BE",
            "BZ",
            "BJ",
            "BM",
            "BT",
            "BO",
            "BQ",
            "BA",
            "BW",
            "BV",
            "BR",
            "IO",
            "BN",
            "BG",
            "BF",
            "BI",
            "CV",
            "KH",
            "CM",
            "CA",
            "KY",
            "CF",
            "TD",
            "CL",
            "CN",
            "CX",
            "CC",
            "CO",
            "KM",
            "CG",
            "CD",
            "CK",
            "CR",
            "CI",
            "HR",
            "CU",
            "CW",
            "CY",
            "CZ",
            "DK",
            "DJ",
            "DM",
            "DO",
            "EC",
            "EG",
            "SV",
            "GQ",
            "ER",
            "EE",
            "SZ",
            "ET",
            "FK",
            "FO",
            "FJ",
            "FI",
            "FR",
            "GF",
            "PF",
            "TF",
            "GA",
            "GM",
            "GE",
            "DE",
            "GH",
            "GI",
            "GR",
            "GL",
            "GD",
            "GP",
            "GU",
            "GT",
            "GG",
            "GN",
            "GW",
            "GY",
            "HT",
            "HM",
            "VA",
            "HN",
            "HK",
            "HU",
            "IS",
            "IN",
            "ID",
            "IR",
            "IQ",
            "IE",
            "IM",
            "IL",
            "IT",
            "JM",
            "JP",
            "JE",
            "JO",
            "KZ",
            "KE",
            "KI",
            "KP",
            "KR",
            "XK",
            "KW",
            "KG",
            "LA",
            "LV",
            "LB",
            "LS",
            "LR",
            "LY",
            "LI",
            "LT",
            "LU",
            "MO",
            "MG",
            "MW",
            "MY",
            "MV",
            "ML",
            "MT",
            "MH",
            "MQ",
            "MR",
            "MU",
            "YT",
            "MX",
            "FM",
            "MD",
            "MC",
            "MN",
            "ME",
            "MS",
            "MA",
            "MZ",
            "MM",
            "NA",
            "NR",
            "NP",
            "NL",
            "NC",
            "NZ",
            "NI",
            "NE",
            "NG",
            "NU",
            "NF",
            "MK",
            "MP",
            "NO",
            "OM",
            "PK",
            "PW",
            "PS",
            "PA",
            "PG",
            "PY",
            "PE",
            "PH",
            "PN",
            "PL",
            "PT",
            "PR",
            "QA",
            "RE",
            "RO",
            "RU",
            "RW",
            "BL",
            "SH",
            "KN",
            "LC",
            "MF",
            "PM",
            "VC",
            "WS",
            "SM",
            "ST",
            "SA",
            "SN",
            "RS",
            "SC",
            "SL",
            "SG",
            "SX",
            "SK",
            "SI",
            "SB",
            "SO",
            "ZA",
            "GS",
            "SS",
            "ES",
            "LK",
            "SD",
            "SR",
            "SJ",
            "SE",
            "CH",
            "SY",
            "TW",
            "TJ",
            "TZ",
            "TH",
            "TL",
            "TG",
            "TK",
            "TO",
            "TT",
            "TN",
            "TR",
            "TM",
            "TC",
            "TV",
            "UG",
            "UA",
            "AE",
            "GB",
            "UM",
            "US",
            "UY",
            "UZ",
            "VU",
            "VE",
            "VN",
            "VG",
            "VI",
            "WF",
            "EH",
            "YE",
            "ZM",
            "ZW",
            "",
        ]
    ] = None

    entity_type: Optional[Literal["INDIVIDUAL", "COMPANY", "VESSEL", "AIRCRAFT", "OTHER", ""]] = None

    formatted_text: Optional[str] = None

    formatted_text_en: Optional[str] = None

    formatted_title: Optional[str] = None

    formatted_title_en: Optional[str] = None

    image: Optional[str] = None

    language: Optional[
        Literal[
            "af",
            "ar",
            "az",
            "bg",
            "be",
            "bn",
            "br",
            "bs",
            "ca",
            "cs",
            "cy",
            "da",
            "de",
            "el",
            "en",
            "eo",
            "es",
            "et",
            "eu",
            "fa",
            "fi",
            "fr",
            "fy",
            "ga",
            "gd",
            "gl",
            "he",
            "hi",
            "hr",
            "hu",
            "hy",
            "ia",
            "id",
            "ig",
            "io",
            "is",
            "it",
            "ja",
            "ka",
            "kk",
            "km",
            "kn",
            "ko",
            "ky",
            "lb",
            "lt",
            "lv",
            "mk",
            "ml",
            "mn",
            "mr",
            "my",
            "ne",
            "nl",
            "no",
            "os",
            "pa",
            "pl",
            "pt",
            "ro",
            "ru",
            "sk",
            "sl",
            "sq",
            "sr",
            "sv",
            "sw",
            "ta",
            "te",
            "tg",
            "th",
            "tk",
            "tr",
            "tt",
            "uk",
            "ur",
            "uz",
            "vi",
            "zh",
            "",
        ]
    ] = None

    nationality: Optional[str] = None

    pep_related_to: Optional[str] = None
    """Name of the PEP this person is related to (family / associate only)."""

    pep_relationship: Optional[Literal["SELF", "FAMILY", "ASSOCIATE", ""]] = None
    """How this person relates to the PEP status: self, family or associate.

    - `SELF` - Self
    - `FAMILY` - Family member
    - `ASSOCIATE` - Close associate
    """

    pep_tier: Optional[Literal["TIER_1", "TIER_2", "TIER_3", "INTERNATIONAL_ORG", ""]] = None
    """PEP tier of this match (national / regional / local / international).

    - `TIER_1` - Tier 1 (national)
    - `TIER_2` - Tier 2 (regional)
    - `TIER_3` - Tier 3 (local / SOE)
    - `INTERNATIONAL_ORG` - International organization
    """

    soe_legal_form: Optional[str] = None

    soe_ownership_percentage: Optional[float] = None
    """Percentage of government ownership, when reported."""

    soe_parent_entity: Optional[str] = None
    """Immediate parent or controlling government entity."""

    soe_relationship_type: Optional[
        Literal["WHOLLY_OWNED", "MAJORITY_OWNED", "MINORITY_OWNED", "STATE_CONTROLLED", "GOVERNMENT_LINKED", ""]
    ] = None
    """
    Nature of this match's government relationship (ownership level or control
    without ownership).

    - `WHOLLY_OWNED` - Wholly state-owned
    - `MAJORITY_OWNED` - Majority state-owned
    - `MINORITY_OWNED` - Minority state-owned
    - `STATE_CONTROLLED` - State-controlled
    - `GOVERNMENT_LINKED` - Government-linked
    """

    source_date: Optional[datetime] = None

    source_name: Optional[str] = None

    source_type: Optional[Literal["news", "icij", "enforcement"]] = None
    """
    - `news` - News
    - `icij` - ICIJ
    - `enforcement` - Enforcement
    """

    text: Optional[str] = None

    text_en: Optional[str] = None

    title: Optional[str] = None

    title_en: Optional[str] = None

    url: Optional[str] = None
