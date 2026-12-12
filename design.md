# Bihar Vikas Central School — Website Design Specification

## 1. Project Overview

**Project:** Bihar Vikas Central School Website  
**Type:** Static, multi-page school website  
**Technology:** HTML5, CSS3, Vanilla JavaScript  
**Backend / Database:** None  
**Design Direction:** Minimal, clean, trustworthy, academic, and mobile-first

The website should present the school clearly to parents, students, and visitors. It should make essential information easy to find without visual clutter, excessive animation, or unnecessary decorative elements.

> **Important:** School-specific details such as address, phone number, email, affiliation, classes offered, facilities, fees, and achievements must be confirmed by the school before launch. Use clearly marked placeholders until verified.

## 2. Design Goals

1. Build trust through a professional and consistent visual identity.
2. Make admissions and contact information easy to access.
3. Present academics, facilities, school life, and notices in a structured way.
4. Work smoothly on mobile phones, tablets, laptops, and desktops.
5. Keep the interface lightweight and fast, with no framework dependency.
6. Ensure the site remains easy to update by editing static HTML and JavaScript data.

## 3. Visual Identity

### Color Palette

Use a restrained palette with one primary color, one accent color, and neutral backgrounds.

| Role | Color | Hex |
|---|---|---|
| Primary | Deep navy blue | `#17365D` |
| Primary hover | Dark navy | `#102844` |
| Accent | Muted gold | `#D6A84F` |
| Main background | White | `#FFFFFF` |
| Alternate background | Soft cool grey | `#F5F7FA` |
| Main text | Charcoal | `#202833` |
| Secondary text | Slate grey | `#667085` |
| Borders | Light grey | `#E5E9EF` |
| Success / notice | Muted green | `#34765A` |

**Usage rules:**
- Navy is used for the header, headings, important links, and primary buttons.
- Gold is used sparingly for small highlights, icons, and section details.
- White is the default content background.
- Soft grey separates sections without heavy visual blocks.
- Avoid gradients, neon colors, and large areas of saturated accent color.

### Typography

Use a simple, readable font system.

- **Headings:** `Poppins`, fallback `Arial, sans-serif`
- **Body:** `Inter`, fallback `Arial, sans-serif`
- If external font loading is unavailable, the site must remain visually usable with system fonts.

Suggested hierarchy:
- H1: 42–52px desktop, 32–36px mobile
- H2: 30–36px desktop, 25–28px mobile
- H3: 20–22px
- Body: 16px, line-height 1.6
- Small labels: 13–14px

Use medium or semibold weights. Avoid overly bold text and long all-caps headings.

## 4. Layout and UI Principles

- Maximum content width: `1160px`
- Center content with consistent horizontal padding.
- Use a 12-column grid on desktop and a single-column layout on mobile.
- Section spacing: approximately 72–88px desktop and 48–56px mobile.
- Card radius: 8–12px.
- Button radius: 6px.
- Borders should be subtle; use shadows only when needed to separate an element from its background.
- Use consistent spacing tokens: 4, 8, 12, 16, 24, 32, 48, 64px.
- Keep paragraphs short and scannable.

## 5. Website Structure

Create the following pages:

1. `index.html` — Home
2. `about.html` — About the School
3. `academics.html` — Academics
4. `admissions.html` — Admissions
5. `facilities.html` — Facilities
6. `gallery.html` — Gallery
7. `notices.html` — Notices / News
8. `contact.html` — Contact

A shared navigation header and footer should appear on every page.

## 6. Global Header and Navigation

### Desktop

- Slim top information strip with verified phone number, email, and school hours.
- Main header below it:
  - School logo or temporary monogram on the left.
  - School name: **Bihar Vikas Central School**.
  - Navigation links on the right.
  - A prominent **Enquire Now** or **Admissions** button.
- Header may become sticky after scrolling, but should not cover page content.

### Mobile

- Show the school monogram and shortened school name.
- Use a menu button with an accessible expanded/collapsed state.
- Open navigation as a simple vertical panel.
- Close the menu after a navigation link is selected.
- Prevent horizontal scrolling.

### Navigation Items

Home · About · Academics · Facilities · Admissions · Gallery · Notices · Contact

## 7. Page-by-Page Design

### 7.1 Home — `index.html`

**Purpose:** Give visitors a clear first impression and direct them to important information.

#### Section A: Hero

- Two-column layout on desktop; stacked layout on mobile.
- Left side:
  - Small eyebrow text: `WELCOME TO BIHAR VIKAS CENTRAL SCHOOL`
  - Main heading: `Learning Today. Leading Tomorrow.`
  - Short introduction about the school's educational approach.
  - Primary CTA: `Explore Admissions`
  - Secondary CTA: `Discover Our School`
- Right side:
  - One authentic school photograph, ideally showing the campus or students engaged in learning.
  - Use a simple rectangular image with a subtle border or small radius.
- Do not use a carousel or auto-playing video.

#### Section B: Quick Highlights

Display three or four concise items, only after verification:
- Classes offered
- Years of educational service
- Learning approach
- Key school facility

Do not invent numbers, awards, board affiliation, or claims.

#### Section C: Welcome Message

- Section heading: `A Place to Learn and Grow`
- Short principal / school introduction.
- Optional principal photograph.
- Add the principal's name and designation only when confirmed.

#### Section D: Academics Overview

Show three simple cards:
- Foundational Learning
- Academic Development
- Co-curricular Learning

Each card contains a short description and a text link to the Academics page. Avoid claiming a specific curriculum or board until confirmed.

#### Section E: Facilities Preview

Use a clean image-and-text layout with three or four verified facilities, such as:
- Classrooms
- Library
- Science or computer facilities
- Sports and activity areas

Only display facilities that actually exist at the school.

#### Section F: School Life / Gallery Preview

- Use a grid of 3–4 authentic photographs.
- Add a `View Gallery` link.
- Avoid stock photos that could misrepresent the school.

#### Section G: Notice Preview

- Show the latest 3 notices.
- Each item includes date, title, and a `Read More` link.
- Keep notices in a static JavaScript array so staff can update them easily.

#### Section H: Admissions CTA

A simple navy background section:
- Heading: `Give Your Child a Strong Foundation`
- One short supporting sentence.
- Button: `Admission Enquiry`

#### Section I: Footer

Include:
- School name and short description.
- Quick links.
- Verified address and contact information.
- School hours, if confirmed.
- Copyright year generated using JavaScript.

### 7.2 About — `about.html`

**Purpose:** Explain the school's identity and educational values.

Sections:
1. Page banner with title and breadcrumb.
2. School introduction and history.
3. Vision and mission in two simple panels.
4. Educational values as a short icon-and-text list.
5. Principal's message, if approved.
6. Campus photograph.
7. CTA linking to Admissions or Contact.

Do not fabricate the school's founding year, founder, principal, achievements, or history.

### 7.3 Academics — `academics.html`

**Purpose:** Help parents understand the academic offering.

Sections:
1. Page heading and short introduction.
2. Classes / grade levels offered — use confirmed class ranges.
3. Teaching and learning approach.
4. Assessment and student progress information.
5. Co-curricular activities.
6. Frequently asked academic questions.

If class-specific details are not available, use a clearly labelled placeholder in development and omit it from the public website until confirmed.

### 7.4 Admissions — `admissions.html`

**Purpose:** Explain how parents can enquire about admission.

Sections:
1. Admissions hero with `Enquire Now` CTA.
2. Classes for which admission is open — update only with current school information.
3. Admission process displayed as 3–4 steps:
   - Contact the school.
   - Obtain admission information.
   - Visit / submit documents, as instructed by the school.
   - Complete the school's admission process.
4. Required documents — publish only after school confirmation.
5. Fee information — show only if the school authorizes publication.
6. Admission FAQ.
7. Contact details and enquiry CTA.

**Static enquiry form behaviour:**
- Fields: Parent / Guardian Name, Phone Number, Student Name, Class Applying For, Message.
- Validate required fields and phone number format in JavaScript.
- Since there is no backend, database, or form service, the form cannot securely store or deliver submissions.
- On submit, show a clear message: `This demo form does not send your enquiry. Please contact the school directly using the phone number or email shown here.`
- Optionally provide a `Call School` link using a verified telephone number.
- Do not display a false `Enquiry submitted successfully` message.

### 7.5 Facilities — `facilities.html`

**Purpose:** Present the campus and learning environment accurately.

Use a responsive image grid. Each facility should have:
- Authentic photograph
- Facility name
- One or two sentence description

Possible categories, only if present:
- Classrooms
- Library
- Computer Lab
- Science Lab
- Sports
- Transport
- Safety and hygiene

Do not list a facility simply because it is common in other schools.

### 7.6 Gallery — `gallery.html`

**Purpose:** Show real school activities and campus photographs.

- Responsive grid with consistent image ratios.
- Optional category filters: Campus, Events, Activities, Classrooms.
- Use vanilla JavaScript to filter images.
- Clicking an image opens a lightweight accessible lightbox.
- Lightbox must close using a close button, Escape key, and backdrop click.
- Add descriptive alt text.
- Obtain appropriate permission before publishing identifiable student photographs.

### 7.7 Notices — `notices.html`

**Purpose:** Provide a simple public notice board.

- List notices newest first.
- Each notice has a date, title, category, and short description.
- Optional category filters.
- Store notice data in `assets/js/data.js`.
- Add a clear empty state when no notices exist.
- Do not create fake dates, exam schedules, holidays, or admission announcements.

### 7.8 Contact — `contact.html`

**Purpose:** Make it easy for parents to contact or locate the school.

Sections:
1. Page heading.
2. Contact information cards:
   - Address
   - Phone
   - Email
   - Office hours
3. Map area using an approved map embed or a link to the school's verified map location.
4. Contact CTA with click-to-call and email links.
5. Optional static contact form with the same no-backend disclosure described above.

Do not invent an address, phone number, email, or map location.

## 8. Responsive Behaviour

### Breakpoints

- Mobile: below `600px`
- Tablet: `600px–900px`
- Desktop: above `900px`

### Mobile Requirements

- Single-column content sections.
- Navigation collapses into a menu.
- Buttons should be comfortably tappable (minimum target around 44px).
- Images should scale without distortion.
- Tables, if used, must not overflow the viewport.
- Body text should remain at least 16px for primary content.
- No horizontal scrolling.

### Tablet Requirements

- Use two-column layouts where space permits.
- Keep card grids flexible.
- Navigation may use a compact layout if all links do not fit.

## 9. Motion and Interaction

Keep motion subtle and optional:
- Small hover color change on links and buttons.
- Short transition on cards.
- Mobile navigation open / close.
- Gallery filtering and lightbox.
- Notice filtering.
- FAQ accordion, if used.

Avoid:
- Scroll-jacking
- Parallax effects
- Auto-playing media
- Large entrance animations
- Constantly moving elements

Respect `prefers-reduced-motion` and ensure all content remains accessible when animations are disabled.

## 10. Technical Architecture

Use only HTML, CSS, and vanilla JavaScript. No React, Vue, Angular, Bootstrap, Tailwind, jQuery, backend, or database.

### Suggested Folder Structure

```text
bihar-vikas-school/
│
├── index.html
├── about.html
├── academics.html
├── admissions.html
├── facilities.html
├── gallery.html
├── notices.html
├── contact.html
│
└── assets/
    ├── css/
    │   └── style.css
    │
    ├── js/
    │   ├── main.js
    │   └── data.js
    │
    └── images/
        ├── logo.png
        ├── campus/
        ├── facilities/
        ├── gallery/
        └── staff/
```

### Responsibilities

**`style.css`**
- CSS reset / base styles
- Color and spacing variables
- Typography
- Header and navigation
- Buttons and cards
- Page sections
- Forms
- Gallery and lightbox
- Responsive media queries
- Reduced-motion support

**`main.js`**
- Mobile navigation
- Current year in footer
- Gallery filters and lightbox
- Notice filters
- FAQ accordion
- Client-side form validation and honest demo messaging

**`data.js`**
- Notices
- Gallery metadata, if needed
- Other repeatable static content

Use relative links so the site can be hosted on ordinary static hosting.

## 11. Accessibility and Quality

- Use semantic HTML5 elements: `header`, `nav`, `main`, `section`, `article`, and `footer`.
- Maintain a logical heading order.
- Provide meaningful `alt` text for informative images.
- Use visible keyboard focus states.
- Ensure adequate color contrast.
- Make all navigation and interactive elements keyboard accessible.
- Associate every form field with a visible label.
- Use buttons for actions and links for navigation.
- Add page-specific titles and meta descriptions.
- Add a favicon and a consistent logo.
- Test all pages at common mobile and desktop widths.
- Check the browser console for JavaScript errors.
- Optimize image dimensions and file sizes.

## 12. Content and Asset Requirements

Collect these details from the school before final deployment:

- Official school logo
- Full official school name
- Confirmed postal address
- Official phone number and email
- School office hours
- Principal's approved message and photograph
- Classes / grades offered
- Board affiliation, if any
- School history and verified milestones
- Confirmed facilities
- Admission process and current admission status
- Approved fee information, if it will be published
- Real campus, classroom, event, and activity photographs
- Approved notices and academic calendar information

Use temporary placeholders during development, but never publish placeholder contact information or unverified claims.

## 13. SEO Basics

For every page:
- Unique and descriptive `<title>`.
- Unique meta description.
- One clear H1.
- Descriptive internal links.
- Descriptive image filenames and alt text.
- Open Graph title, description, and image where suitable.

Suggested homepage title:

`Bihar Vikas Central School | Official Website`

Suggested homepage description:

`Explore Bihar Vikas Central School, including school information, academics, facilities, admissions, notices, and contact details.`

Do not add unsupported claims such as “best school in Bihar” or unverified rankings.

## 14. Final Design Direction

The finished website should feel like a modern educational institution's official website:

- Minimal, not empty.
- Professional, not corporate-heavy.
- Welcoming, not childish.
- Informative, not crowded.
- Consistent across all pages.
- Fast and easy to navigate.

**Primary visual impression:** white space, deep navy typography, restrained gold accents, authentic school photography, clear navigation, and direct calls to action.

## 15. Acceptance Checklist

- [ ] All 8 pages are present and linked correctly.
- [ ] Shared header and footer are consistent.
- [ ] Mobile navigation works with keyboard and touch.
- [ ] Layout works at mobile, tablet, and desktop widths.
- [ ] No backend, database, or framework is used.
- [ ] All buttons and links have meaningful behaviour.
- [ ] Static forms clearly disclose that they do not submit data.
- [ ] Gallery filters and lightbox work.
- [ ] Notices are driven by editable static data.
- [ ] No fake school facts, contact details, facilities, or notices are published.
- [ ] Images are authentic, optimized, and used with permission.
- [ ] Accessibility basics and reduced-motion support are implemented.
- [ ] No horizontal overflow or console errors remain.
