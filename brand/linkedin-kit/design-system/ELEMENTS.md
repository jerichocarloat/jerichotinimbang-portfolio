# Element kit

232 flat elements, drawn for Jericho's brand. Use them by name in a spec's `elements` list. Files are in `assets/elements/svg/`, the index in `assets/elements/elements.json`, and a picture of all of them in `assets/elements/contact-sheet.png`.

Search from the command line:

```bash
python3 tools/render.py --elements chart
```

Rules for using them are in `DESIGN-SYSTEM.md`, section 7. In short: two to four per slide, related to the subject, one large and the rest small, never recoloured, never over text.

## Pick by subject

| The post is about | Reach for |
|---|---|
| Brand, positioning, voice | Megaphone, Brand pill, Target, Flag, Speech bubble, Quote, Idea |
| Website, landing page, build | Browser, Web pill, Window stack, Wireframe, Code, Cursor colour, Phone, Button |
| Paid media, ads, leads | Ads pill, Target, Funnel, Magnet, Coin, Price tag, Growth arrow, Rocket |
| Data, results, reporting | Data pill, Bar chart, Line chart, Growth arrow, Up card, Percent, Gauge, Donut chart |
| CRM, lifecycle, email | Envelope, Bell, Paper plane, Conversation, Refresh, Calendar, Funnel bars |
| Testing, method, control groups | A B test, Scatter, Table, Database, Search, Toggle |
| Design, identity, brand book | Layers, Swatches, Palette, Colour wheel, Pen nib, Type, Artboard |
| Strategy, a plan, a rule | Target, Key, Idea, Flag, Number one, Dotted route |
| Teardown, before and after | Arrow up right, Search, Eye, Both ways, Crop |
| Hiring, open to work, contact | Open to work, Hello, Smile, Cursor, Globe, Location pin, Paper plane |
| Wins and milestones | Trophy, Five stars, Hundred, Yes, New burst, Crown |
| Money, cost, budget | Coin, Coin stack, Price tag, Card, Percent, Down arrow badge |
| Time zones, remote work | Globe, Clock, Sun, Moon, Location pin |
| Decoration next to an anchor (one per slide) | Spark, Spark trio, Burst 12, Wave, Star 4, Asterisk |

The four discipline pills (Brand pill, Web pill, Ads pill, Data pill) are the quickest way to say which part of the job a post is about. Use the one that matches, in its own colour: brand is red, web is blue, ads is green, data is violet.

Some elements are mostly one colour and disappear on the same ground. Keep these apart: Megaphone and Brand pill on red, Web pill on blue, Growth arrow and Ads pill on green, Data pill on violet, Cursor on ink. `assets/elements/elements.json` lists each element's colours as shares (`"colours": {"#ff0033": 0.73, ...}`), and the renderer warns when an element is 60% or more the colour of its ground. One exception is intended: Smile on the yellow end card shows only the face lines.

## All elements by category

Number, then name. The name is what goes in the spec; the number works too.

### Geometry (44)

1 Pinwheel, 2 Clover, 3 Two and two, 4 Leaf pair, 5 Wave tile, 6 Sunrise tile, 7 Arch tile, 8 Corner dots, 9 Diamond set, 10 Triangles, 11 Arrow tile, 12 Rings and blocks, 13 Fish scale, 14 Stair tile, 15 Eye tile, 16 Moon tile, 17 Petal tile, 18 Checker, 19 Flag tile, 20 Keyhole tile, 21 Arch, 22 Double arch, 23 Stairs, 24 Totem, 25 Totem two, 26 Eclipse, 27 Overlap, 28 Target block, 29 Pills, 30 Capsule cross, 31 Plus, 32 Soft plus, 33 Hexagon, 34 Diamond, 35 Cube, 36 Slice, 37 Heart, 38 Scallop, 39 Half stack, 40 Quarter fan, 41 Rings linked, 42 Semicircle pair, 43 Split circle, 44 Triangle stack

### Bursts (16)

45 Burst 8, 46 Burst 12, 47 Burst 16, 48 Burst 24, 49 Star 5, 50 Star 6, 51 Star 4, 52 Star 10, 53 Burst 32, 54 Spark, 55 Spark trio, 56 Asterisk, 57 Asterisk eight, 58 Rays, 59 Pop, 60 Seal

### Blooms (10)

61 Daisy, 62 Clover bloom, 63 Five petal, 64 Six petal, 65 Sunflower, 66 Tulip, 67 Pinwheel bloom, 68 Petal ring, 69 Leaf sprig, 70 Rosette

### Blobs (8)

71 Blob one, 72 Blob two, 73 Blob three, 74 Blob four, 75 Blob five, 76 Blob six, 77 Bean, 78 Puddle

### Lines (14)

79 Wave, 80 Zigzag, 81 Spiral, 82 Loop, 83 Spring, 84 Scribble, 85 Underline, 86 Circle mark, 87 Arcs, 88 Dash ring, 89 Cross hatch, 90 Dotted route, 91 Bolt line, 92 Knot

### Arrows (12)

93 Arrow up, 94 Arrow up right, 95 Arrow right pill, 96 Chevrons, 97 U turn, 98 Swoop, 99 Both ways, 100 Cursor, 101 Cursor colour, 102 Growth arrow, 103 Down arrow badge, 104 Refresh

### Patterns (10)

105 Dots, 106 Stripes, 107 Checkerboard, 108 Concentric, 109 Waves, 110 Grid, 111 Halftone, 112 Chevron field, 113 Quarter field, 114 Spark field

### Sky (12)

115 Sun, 116 Moon, 117 Cloud, 118 Rainbow, 119 Planet, 120 Drop, 121 Flame, 122 Bolt, 123 Mountain, 124 Globe, 125 Leaf, 126 Shooting star

### Marketing (34)

127 Megaphone, 128 Funnel, 129 Target, 130 Magnet, 131 Envelope, 132 Bell, 133 Speech bubble, 134 Conversation, 135 Quote, 136 Like, 137 Five stars, 138 Price tag, 139 Coin, 140 Coin stack, 141 Calendar, 142 Search, 143 Rocket, 144 Flag, 145 Key, 146 Lock, 147 Link, 148 Location pin, 149 Paper plane, 150 Gift, 151 Trophy, 152 Crown, 153 Gem, 154 Idea, 155 Shopping bag, 156 Card, 157 Ticket, 158 Eye, 159 Clock, 160 New burst

### Data (16)

161 Bar chart, 162 Bars across, 163 Line chart, 164 Pie chart, 165 Donut chart, 166 Area chart, 167 Scatter, 168 Table, 169 Database, 170 Gauge, 171 Percent, 172 A B test, 173 Up card, 174 Sum, 175 Funnel bars, 176 Stack bars

### Design (16)

177 Pen nib, 178 Bezier, 179 Layers, 180 Palette, 181 Colour wheel, 182 Swatches, 183 Aperture, 184 Camera, 185 Picture, 186 Crop, 187 Ruler, 188 Pencil, 189 Eyedropper, 190 Type, 191 Artboard, 192 Brush

### Web (16)

193 Browser, 194 Code, 195 Braces, 196 Phone, 197 Toggle, 198 Slider, 199 Button, 200 Search bar, 201 Loading, 202 Upload, 203 Hashtag, 204 At, 205 QR, 206 Terminal, 207 Window stack, 208 Wireframe

### Faces (8)

209 Smile, 210 Wink, 211 Square face, 212 Star face, 213 Blob face, 214 Heart eyes, 215 Cool, 216 Flower face

### Badges (16)

217 Brand pill, 218 Web pill, 219 Ads pill, 220 Data pill, 221 Monogram, 222 Monogram serif, 223 Ampersand, 224 Hundred, 225 Hello, 226 Open to work, 227 Number one, 228 Question, 229 Exclaim, 230 Plus one, 231 Yes, 232 Full stack
