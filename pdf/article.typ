// Pandoc template for A4 article PDFs.
// Driven by pdf/build.py; all PDF-only styling lives here.

#set document(title: [$title$])
#set page(
  paper: "a4",
  margin: (x: 21mm, top: 26mm, bottom: 23mm),
  header: context {
    if counter(page).get().first() > 1 {
      set text(font: "JetBrains Mono", size: 6.8pt, fill: rgb("#6f6a5f"))
      grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        text(tracking: 0.08em, weight: 600)[MAXWELL JENSEN],
        [maxwelljensen.eu],
      )
      v(-2.8mm)
      line(length: 100%, stroke: 0.45pt + rgb("#d8d2c2"))
    }
  },
  footer: context {
    set text(font: "JetBrains Mono", size: 7pt, fill: rgb("#6f6a5f"))
    align(right, counter(page).display("1 / 1", both: true))
  },
)

#set text(
  font: ("Instrument Sans",),
  size: 10.5pt,
  fill: rgb("#282828"),
  lang: "$lang$",
  hyphenate: true,
)
#set par(justify: true, leading: 0.78em, spacing: 1.15em)
#set heading(numbering: none)
#set table(inset: 6pt, stroke: 0.45pt + rgb("#d8d2c2"))
#set footnote(numbering: "1.")

#show link: it => {
  set text(fill: rgb("#282828"))
  underline(stroke: 0.5pt + rgb("#98961a"), offset: 2pt, it)
}

#show raw: set text(font: "JetBrains Mono", size: 8.5pt)
#show raw.where(block: true): it => block(
  width: 100%,
  fill: rgb("#282828"),
  inset: (x: 10pt, y: 8pt),
  radius: 1pt,
  above: 1.1em,
  below: 1.1em,
  text(fill: rgb("#ebdbb2"), it),
)

#show heading.where(level: 2): it => block(
  above: 1.65em,
  below: 0.55em,
  sticky: true,
  text(font: "Instrument Serif", size: 21pt, weight: 400, fill: rgb("#282828"), it.body),
)

#show heading.where(level: 3): it => block(
  above: 1.25em,
  below: 0.4em,
  sticky: true,
  text(font: "Instrument Serif", size: 15pt, weight: 400, fill: rgb("#282828"), it.body),
)

#show quote.where(block: true): it => block(
  width: 100%,
  fill: rgb("#f6f1e4"),
  stroke: (left: 2.5pt + rgb("#98961a")),
  inset: (x: 11pt, y: 8pt),
  radius: 1pt,
  above: 1.15em,
  below: 1.15em,
  it.body,
)

#show figure.where(kind: table): it => block(
  width: 100%,
  above: 1.2em,
  below: 1.2em,
  it,
)

// ---------- PDF-only shortcode helpers ----------

#let pdf-callout(kind: "note", title: none, body) = {
  let palette = (
    note: (fill: rgb("#f6f1e4"), stroke: rgb("#282828"), ink: rgb("#282828")),
    info: (fill: rgb("#f7f1df"), stroke: rgb("#98961a"), ink: rgb("#282828")),
    warning: (fill: rgb("#ebdbb2"), stroke: rgb("#282828"), ink: rgb("#282828")),
    important: (fill: rgb("#ebdbb2"), stroke: rgb("#282828"), ink: rgb("#282828")),
    error: (fill: rgb("#282828"), stroke: rgb("#282828"), ink: rgb("#ebdbb2")),
    default: (fill: rgb("#f6f1e4"), stroke: rgb("#282828"), ink: rgb("#282828")),
  )
  let c = palette.at(kind, default: palette.note)
  block(
    width: 100%,
    fill: c.fill,
    stroke: (left: 2.5pt + c.stroke, rest: 0.55pt + c.stroke),
    inset: (x: 10pt, y: 8pt),
    radius: 1pt,
    above: 1.15em,
    below: 1.15em,
    breakable: false,
  )[
    #if title != none {
      block(below: 3pt)[
        #text(font: "JetBrains Mono", size: 7.6pt, weight: 600, tracking: 0.05em, fill: c.ink)[#title]
      ]
    }
    #set text(fill: c.ink)
    #set par(justify: true)
    #body
  ]
}

#let pdf-figure(
  src,
  title: none,
  caption: none,
  attribution: none,
  href: none,
) = {
  block(
    width: 100%,
    above: 1.25em,
    below: 1.25em,
    breakable: false,
  )[
    #align(center)[
      #if href != none {
        link(href, image(src, width: 100%))
      } else {
        image(src, width: 100%)
      }
    ]
    #if title != none or caption != none or attribution != none {
      block(above: 5pt, width: 100%)[
        #align(center)[
          #if title != none {
            block(below: 2pt)[
              #text(font: "JetBrains Mono", size: 7.4pt, weight: 600, tracking: 0.05em)[#title]
            ]
          }
          #if caption != none {
            block[
              #text(size: 8.6pt, fill: rgb("#282828"))[#caption]
            ]
          }
          #if attribution != none {
            block(above: 2pt)[
              #text(size: 8pt, fill: rgb("#5f5b51"))[#attribution]
            ]
          }
        ]
      ]
    }
  ]
}

#let pdf-cover(src) = {
  block(
    width: 100%,
    above: 2pt,
    below: 20pt,
    breakable: false,
  )[#image(src, width: 100%)]
}

#let pdf-youtube(id, title: "YouTube video") = {
  let url = "https://www.youtube.com/watch?v=" + id
  block(
    width: 100%,
    fill: rgb("#f6f1e4"),
    stroke: 0.6pt + rgb("#282828"),
    inset: (x: 10pt, y: 8pt),
    radius: 1pt,
    above: 1.15em,
    below: 1.15em,
  )[
    #text(font: "JetBrains Mono", size: 7pt, weight: 600, tracking: 0.06em, fill: rgb("#67650c"))[VIDEO]
    #block(above: 2pt)[#text(size: 9.4pt)[#title]]
    #block(above: 2pt)[#link(url)[#url]]
  ]
}

// ---------- Document ----------

#block(width: 100%, below: 14pt)[
  #grid(
    columns: (1fr, auto),
    align: (left + bottom, right + bottom),
    text(font: "JetBrains Mono", size: 7.6pt, weight: 600, tracking: 0.08em)[MAXWELL JENSEN],
    text(font: "JetBrains Mono", size: 7.2pt, fill: rgb("#5f5b51"))[maxwelljensen.eu],
  )
  #v(4pt)
  #line(length: 100%, stroke: 1.4pt + rgb("#282828"))
]

#block(width: 100%, below: 7pt)[
  #text(font: "Instrument Serif", size: 31pt, weight: 400, tracking: -0.02em)[$title$]
]

$if(description)$
#block(width: 100%, below: 9pt)[
  #set par(justify: false)
  #text(size: 11pt, fill: rgb("#5f5b51"))[$description$]
]
$endif$

$if(pdf-date)$
#block(width: 100%, below: 18pt)[
  #text(font: "JetBrains Mono", size: 7.4pt, fill: rgb("#5f5b51"), tracking: 0.04em)[$pdf-date$]
  $if(pdf-tags)$
  #text(font: "JetBrains Mono", size: 7.4pt, fill: rgb("#5f5b51"))[ · $pdf-tags$]
  $endif$
]
$endif$

$body$
