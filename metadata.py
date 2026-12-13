"""Generate search, sharing and discovery metadata for the portfolio."""

import json
from html import escape
from xml.etree import ElementTree as ET

from content import linkedin, nav, origin, pdf

SITE_NAME = "Benjamin Ashiagbor"
SOCIAL_IMAGE = origin + "/share.jpg"
SOCIAL_ALT = "Portrait of Benjamin Ashiagbor, banking executive and charity trustee"
ROBOTS = "# Crawling is paused until launch approval.\nUser-agent: *\nDisallow: /\n"

# Keep search descriptions distinct from the first-person page introductions.
PAGES = {
    "": (
        "Benjamin Ashiagbor | UK Banking Executive & Charity Trustee",
        "Benjamin Ashiagbor is Deposits Director at Reliance Bank, a charity trustee and a school governor. Explore his UK banking and board leadership experience.",
        "ProfilePage",
    ),
    "about": (
        "About Benjamin Ashiagbor | Banking & Community Leadership",
        "Read how Benjamin Ashiagbor moved from branch management to deposits leadership at Reliance Bank, alongside his charity and school governance roles.",
        "AboutPage",
    ),
    "board-profile": (
        "Board & Non-Executive Director Profile | Benjamin Ashiagbor",
        "Explore Benjamin Ashiagbor’s board skills in growth, financial stewardship, and governance, plus his interests in UK non-executive and advisory roles.",
        "WebPage",
    ),
    "experience": (
        "Banking Executive Experience | Benjamin Ashiagbor",
        "Follow Benjamin Ashiagbor’s career from HSBC branch management and Metro Bank store leadership to customer experience and deposits at Reliance Bank.",
        "WebPage",
    ),
    "governance": (
        "Charity Trusteeship & School Governance | Benjamin Ashiagbor",
        "Explore Benjamin Ashiagbor’s trusteeship at Waltham Forest Community Hub, his role at More Park Catholic Primary School, and his approach to governance.",
        "WebPage",
    ),
    "insights": (
        "Insights on Charity Banking & Governance | Benjamin Ashiagbor",
        "Read Benjamin Ashiagbor’s commentary on what charities need from banks, along with selected resources on reserves, stewardship, and board governance.",
        "CollectionPage",
    ),
    "speaking": (
        "Speaking on Banking, Trust & Charity Finance | Benjamin Ashiagbor",
        "Explore Benjamin Ashiagbor’s speaking topics on digital banking, charity cash flow, ethical growth, and leadership, and enquire about an engagement.",
        "WebPage",
    ),
    "contact": (
        "Contact Benjamin Ashiagbor | Board & Speaking Enquiries",
        "Contact Benjamin Ashiagbor via LinkedIn about UK board appointments, banking partnerships, media enquiries, speaking engagements, or mentoring.",
        "ContactPage",
    ),
    "privacy": (
        "Privacy Notice | Benjamin Ashiagbor",
        "Read how Benjamin Ashiagbor’s website handles hosting data, external links, and LinkedIn correspondence, and how to exercise your privacy rights.",
        "WebPage",
    ),
}


def page_url(key):
    return origin + "/" + (key + "/" if key else "")


def structured_data(key, title, description, page_type):
    url = page_url(key)
    person = {"@id": origin + "/#benjamin-ashiagbor"}
    website = {"@id": origin + "/#website"}
    image = {
        "@type": "ImageObject",
        "@id": origin + "/#social-image",
        "url": SOCIAL_IMAGE,
        "width": 1200,
        "height": 630,
        "caption": SOCIAL_ALT,
    }
    page = {
        "@type": page_type,
        "@id": url + "#webpage",
        "url": url,
        "name": title,
        "description": description,
        "inLanguage": "en-GB",
        "isPartOf": website,
        "primaryImageOfPage": {"@id": image["@id"]},
    }
    if key in ("", "about", "board-profile"):
        page["mainEntity"] = person

    graph = [
        {
            **person,
            "@type": "Person",
            "name": SITE_NAME,
            "url": page_url(""),
            "image": origin + "/benjamin.jpg",
            "jobTitle": "Deposits Director",
            "worksFor": {"@type": "Organization", "name": "Reliance Bank Limited"},
            "sameAs": [linkedin],
        },
        {
            **website,
            "@type": "WebSite",
            "url": page_url(""),
            "name": SITE_NAME,
            "inLanguage": "en-GB",
            "publisher": person,
        },
        image,
        page,
    ]
    if key:
        breadcrumb_id = url + "#breadcrumb"
        page["breadcrumb"] = {"@id": breadcrumb_id}
        graph.append({
            "@type": "BreadcrumbList",
            "@id": breadcrumb_id,
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": page_url("")},
                {"@type": "ListItem", "position": 2, "name": nav[key], "item": url},
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")


def page_metadata(key):
    if key == "404":
        return (
            "<title>Page not found | Benjamin Ashiagbor</title>\n"
            '<meta name="robots" content="noindex">'
        )

    title, description, page_type = PAGES[key]
    url = page_url(key)

    def meta(attribute, name, value):
        return f'<meta {attribute}="{name}" content="{escape(value)}">'

    open_graph = {
        "og:type": "website",
        "og:site_name": SITE_NAME,
        "og:locale": "en_GB",
        "og:title": title,
        "og:description": description,
        "og:url": url,
        "og:image": SOCIAL_IMAGE,
        "og:image:type": "image/jpeg",
        "og:image:width": "1200",
        "og:image:height": "630",
        "og:image:alt": SOCIAL_ALT,
    }
    twitter = {
        "twitter:card": "summary_large_image",
        "twitter:title": title,
        "twitter:description": description,
        "twitter:image": SOCIAL_IMAGE,
        "twitter:image:alt": SOCIAL_ALT,
    }
    schema = structured_data(key, title, description, page_type)
    return "\n".join([
        f"<title>{escape(title)}</title>",
        meta("name", "description", description),
        f'<link rel="canonical" href="{url}">',
        *(meta("property", name, value) for name, value in open_graph.items()),
        *(meta("name", name, value) for name, value in twitter.items()),
        f'<script type="application/ld+json">{schema}</script>',
    ])


def write_discovery_files(directory):
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for key in nav:
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = page_url(key)
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(directory / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (directory / "robots.txt").write_text(ROBOTS, encoding="utf-8")

    links = "\n".join(
        f"- [{nav[key]}]({page_url(key)}): {PAGES[key][1]}" for key in nav
    )
    guide = (
        "# Benjamin Ashiagbor\n\n"
        "> Personal website of Benjamin Ashiagbor, Deposits Director at Reliance Bank, "
        "charity trustee and school governor in the United Kingdom.\n\n"
        "The site covers banking leadership, governance, board appointment interests, "
        "and speaking topics. It represents Benjamin’s personal views.\n\n"
        f"## Pages\n\n{links}\n\n"
        "## Optional\n\n"
        f"- [Board profile PDF]({origin}/{pdf}): Downloadable summary of board skills, "
        "banking experience, and current governance roles.\n"
    )
    for filename in ("llms.txt", "llm.txt"):
        (directory / filename).write_text(guide, encoding="utf-8")
