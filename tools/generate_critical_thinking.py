"""Build the Word submission. Requires python-docx."""
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submission" / "CW-02 Critical Thinking - Lakshmi Mokshagna Annam.docx"

SECTIONS = [
    ("Q1  Navigator stack mental model", [
        "I think of the Navigator as a stack of routes owned by the app. When Frame Study first opens, HomeScreen is the only route on the stack. The movie list is visible and there is no earlier app screen to return to. In home_screen.dart, tapping Inception calls Navigator.push with a MaterialPageRoute. The stack now contains HomeScreen at the bottom and DetailsScreen at the top. The route builder receives the selected Movie, so the visible details correspond to the tile that was tapped.",
        "If I return to HomeScreen and tap View Watchlist, the stack becomes HomeScreen followed by WatchlistScreen. Opening a saved movie from that screen adds another DetailsScreen above it. Back removes the top route, revealing the screen that opened it. Understanding this order helps me choose when to push and when to pop. For example, returning from details opened through the watchlist should reveal the filtered list. Pushing a new home route on Back would create duplicate screens and make the navigation history confusing."
    ]),
    ("Q2  StatelessWidget and StatefulWidget", [
        "A StatelessWidget describes a UI from its configuration and the context it reads. Its build method can run again when its parent or an inherited dependency changes. My first DetailsScreen could render the Movie fields without owning any changing interaction state. Once I added a bookmark button, the screen needed to update when the saved flag changed. I converted it to a StatefulWidget and placed the lifecycle and rebuild logic in its State object.",
        "In details_screen.dart, the State object subscribes to WatchlistController in initState and removes the listener in dispose. The controller changes the Movie flag and notifies listeners. The listener calls setState so the bookmark icon and tooltip reflect the latest value. I also replace the subscription if the controller changes. My rule of thumb is to use a stateless widget for a screen that only renders supplied values. I use a stateful widget when the screen owns a lifecycle resource, a subscription, or interaction state that must trigger a rebuild. A parent can still own shared state, as the controller does here."
    ]),
    ("Q3  Data architecture", [
        "I defined Movie in movie.dart and kept the sample records in movies_data.dart. Each record contains a title, poster path, cast, synopsis, year, genre, and stable ID. HomeScreen passes the selected object to DetailsScreen. This makes the detail layout reusable because it reads fields from the object regardless of which movie was selected. I can add a film by adding a record and its asset without editing the screen. The same object also lets the watchlist identify the item that the user saved.",
        "For a production REST API, I would introduce a repository that fetches and parses JSON into typed models. I would keep HTTP calls, timeouts, authentication, and error handling outside the widgets. The UI would need loading, empty, failure, and retry states. I would use stable server IDs to connect saved entries to fetched movies and keep local watchlist state separate from remote movie metadata. A mapping layer could validate missing fields and translate poster URLs or cached files into a displayable image source. Tests could then substitute a fake repository and verify each UI state."
    ]),
    ("Q4  Asset management", [
        "I placed five original poster illustrations in assets/images and declared that directory under flutter assets in pubspec.yaml. The trailing slash tells Flutter to include the directory’s files in the app’s asset bundle. I ran flutter pub get after updating the project configuration. Each Movie stores the matching case-sensitive path, and details_screen.dart passes it to Image.asset. ClipRRect rounds the corners, while the image height and BoxFit.contain preserve the poster’s proportions. The home cards use the same paths with BoxFit.cover.",
        "The declaration matters because the running app loads bundled assets by key. One common failure is a spelling or capitalization mismatch between the file and the path. I would compare the exact filename with the Movie record and inspect Flutter’s asset-loading error. Another is incorrect YAML indentation or a missing asset declaration. I would check the structure under flutter, run flutter pub get, and perform a hot restart or rebuild so the bundle is refreshed. I would then open each movie to verify that every poster resolves."
    ]),
    ("Q5  UX design decisions", [
        "I chose a dark navy background, slightly lighter cards, and a mint accent for interactive emphasis. The contrast between the page and cards helps the movie rows stand apart. The Frame Study wordmark gives the app a consistent identity, while the larger Movie library heading establishes the first screen’s purpose. I used short metadata lines for the year and genre so the title remains the first thing a reader notices. Each card pairs a small illustrated poster with a chevron and a generous tap area.",
        "On the detail screen, I placed the poster in a distinct gradient area and grouped the synopsis and cast under clear headings. The cast chips wrap onto additional lines on narrower screens. Consistent spacing separates the sections, and the bookmark icon has a tooltip that describes its current action. These choices support visual hierarchy, consistency, and affordance. With more time, I would test the layout with larger text settings and screen readers on a range of devices. I would also gather feedback on whether the poster illustrations help users recognize films quickly."
    ]),
    ("Q6  State persistence and scalability", [
        "The current WatchlistController keeps changes in memory for the app session. When the process restarts, createSampleMovies creates fresh records and the flags return to false. For a small persistent watchlist, I would store a list of stable movie IDs with shared_preferences. The package provides a simple key-value interface backed by platform storage. I would load the IDs during startup, apply them to the catalog, and save the updated list after each toggle. I would handle write failures and avoid using preferences for critical data because the package does not guarantee durable writes when a call returns.",
        "For a larger collection, I would use sqflite to store rows in a local SQLite database. A table could hold a movie ID, saved timestamp, and personal notes, with queries for sorting and filtering. Transactions can group related changes. SQLite offers a structured schema and more flexible queries, but it requires database initialization, migrations, and more testing. Preferences would be my first choice for a short list of IDs. I would choose SQLite when the product needs relationships, richer metadata, or frequent queries. I consulted the package documentation linked below."
    ]),
    ("Q7  Git workflow and commit culture", [
        "I understand the continuous-development requirement as a way to make the progression of the project reviewable. Small commits show when a feature arrived and give a reviewer a manageable change to inspect. My history separates project setup, the movie model, poster assets, core navigation, and the watchlist. I made these commits during the same working session, so the history demonstrates separate phases without demonstrating work across multiple days. I would keep committing as I made genuine changes over a longer project.",
        "Two actual messages are “feat: add movie model and curated catalog” and “feat: navigate from movie library to detail screens”. The first identifies the data layer and the sample content introduced. The second describes the user-visible navigation behavior. Both use a consistent prefix and an action-oriented summary. The navigation commit covers several related files, which makes sense because the route and destination need to work together. An employer reviewing my portfolio could use this history to understand how I organized the work, inspect individual changes, and see how the application evolved."
    ]),
    ("Q8  Feature brainstorm", [
        "First, I would add search and genre filters so users can find a film quickly as the catalog grows. A SearchBar could update the query and FilterChip widgets could select genres. I would derive the visible list from the current query and show a helpful empty state when nothing matches. This would reduce scrolling and make a larger catalog easier to explore.",
        "Second, I would let users rate watched films and keep a short personal note. A segmented control or a row of accessible rating buttons could capture the score, while a TextField could collect notes. I would store these entries in SQLite with the movie ID. The feature would help users remember their reactions and decide which films to recommend.",
        "Third, I would add a discovery mode that suggests a film from the saved list when the user cannot choose. An AlertDialog could present a randomly selected saved movie with buttons to open its details or draw again. I would handle an empty list with a prompt to save a film first. I would also avoid immediately repeating the last suggestion when several films are available. This gives the watchlist a useful decision-making role while keeping the user in control of the final choice."
    ]),
]


def hyperlink(paragraph, label, url):
    relation = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), relation)
    run = OxmlElement("w:r")
    props = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "245680")
    props.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    props.append(underline)
    run.append(props)
    text = OxmlElement("w:t")
    text.text = label
    run.append(text)
    link.append(run)
    paragraph._p.append(link)


def main():
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = section.bottom_margin = Inches(1)
    section.left_margin = section.right_margin = Inches(1)
    for style in doc.styles:
        if style.type in (1, 2):
            style.font.name = "Times New Roman"
            style.font.size = Pt(12)
            style.font.color.rgb = RGBColor.from_string("000000")
            fonts = style.element.xpath("./w:rPr/w:rFonts")
            if fonts:
                for attribute in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
                    fonts[0].attrib.pop(qn("w:" + attribute), None)
    normal = doc.styles["Normal"].paragraph_format
    normal.space_after = Pt(6)
    normal.line_spacing = 1.1
    doc.styles["Title"].font.size = Pt(18)
    doc.styles["Heading 1"].font.size = Pt(15)
    doc.styles["Heading 1"].paragraph_format.space_before = Pt(12)
    doc.styles["Heading 1"].paragraph_format.space_after = Pt(6)
    for border in doc.styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
        border.set(qn("w:val"), "nil")
    doc.add_paragraph("CW-02 Critical Thinking — Lakshmi Mokshagna Annam", style="Title")
    doc.add_paragraph("December 14, 2026")
    for index, (heading, paragraphs) in enumerate(SECTIONS):
        h = doc.add_heading(heading, level=1)
        if index in (2, 4, 6):
            h.paragraph_format.page_break_before = True
        for paragraph in paragraphs:
            doc.add_paragraph(paragraph)
    doc.add_heading("Package documentation", level=1)
    p = doc.add_paragraph()
    hyperlink(p, "shared_preferences", "https://pub.dev/packages/shared_preferences")
    p.add_run(" and ")
    hyperlink(p, "sqflite", "https://pub.dev/packages/sqflite")
    p.add_run(" on pub.dev.")
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)


if __name__ == "__main__":
    main()
