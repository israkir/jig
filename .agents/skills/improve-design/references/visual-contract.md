# Visual design standard

For a page, a component, or a set of shared design parts. It judges how well a design serves its content. Accessibility follows `../../audit-frontend/references/web-contract.md`.

## Choose the form

Start from the question the reader has, not from the shape of the data.

| The reader asks | Use | Avoid |
|-----------------|-----|-------|
| What is it now? | One large number with its unit, and what it is compared with | A chart with one value |
| Is it all right? | A status with a word and an icon, placed before the details | A sentence that has to be read to the end |
| How near is it to a limit? | A bar with the limit marked on it | A gauge dial, or two numbers left for the reader to compare |
| Which way is it going? | A line, or a sparkline beside the number | A list of past values |
| Which is largest? | Sorted horizontal bars on one scale | A pie, or bars in a random order |
| What is it made of? | One stacked bar, or a pie of two or three parts | Many slices |
| How are two measures related? | A scatter plot | Two axes on one chart |
| How is it spread? | A histogram or a strip of points | The average alone |
| Where or when? | A map, a timeline, or a calendar, when place or time changes the answer | A map used as decoration |
| What is the exact value, or how do items differ on several points? | A table, numbers aligned right with the same decimals | A chart whose values must be guessed |
| What happens in which order? | Numbered steps, or a diagram when it branches | A paragraph |
| Why, or what should I do? | One or two sentences of text | An icon nobody can decode |

## Rules

| Id | Severity | Rule |
|----|----------|------|
| VIS1 | mandatory | The design names its reader and the decision or action it serves. A finding says what that reader loses. A preference with no such cost is not a finding. |
| VIS2 | mandatory | What matters most is seen first. Size, weight, contrast, and position follow the reader's order of need. An item that needs action stands out from those that do not, and a screen, or each item in a list, has one main action. When the project does not show which action is right, none is pushed, and the owner is asked. Everything at the same weight is a defect. |
| VIS3 | mandatory | Each fact has the form that answers its question, from the table above. Text the reader must search, compare, or calculate from becomes a visual, a table, or a number. |
| VIS4 | mandatory | A visual replaces text and does not repeat it. It stays only when it is quicker to understand than the words, and a short fact or an explanation stays as text. A chart carries its title, unit, and period, and labels its lines or bars directly where there is room. |
| VIS5 | mandatory | A visual tells the truth. Bars start at zero, items meant to be compared share a scale, a small trend line may have its own scale when its ends are labelled, and a missing value is a visible gap and never a zero or a joined line. Estimated and old values look different from fresh ones. No value, trend, or target is invented to fill a design. |
| VIS6 | mandatory | Colour has a job, and one colour has one job: action, status, data series, or neutral. Most of the screen is neutral, so that colour means something. Ordered data uses one hue from light to dark, and data with a midpoint uses two hues that meet in a neutral. The same category keeps its colour on every screen. |
| VIS7 | mandatory | Space, type size, weight, radius, and colour come from a small named scale. A value used once is a defect unless it has a reason. Space inside a group is smaller than space between groups, and body text is a comfortable size to read on a phone. |
| VIS8 | recommended | Grouping uses the lightest means that works: space, then alignment, then a line, then a box. A box in a box, a border round everything, and equal cards for unequal things are findings. Density suits the task: tight for scanning many items, open for reading or deciding. A page that grows much longer on a phone needs what matters in the first screen. |
| VIS9 | mandatory | One concept has one shared component, with variants for real differences. A new look is made in that component or token, so that every use gains. A near copy is merged. |
| VIS10 | mandatory | Nothing is lost. Every fact, action, link, and state from before is still there, or its removal is listed and agreed. A detail may move behind one step when the reader seldom needs it. A warning, or the age of a value the reader relies on, never does. |
| VIS11 | mandatory | The new design holds at a phone and a desktop width, in every theme the project has, with long, empty, and missing content. It meets WEB4, WEB5, and WEB6. A chart does not depend on hover. Motion explains a change, is short, and respects the reduced-motion setting. |
| VIS12 | mandatory | A convention may be changed, and never quietly. State what the present rule costs, the new rule in one line, every place it affects, and how each one moves. The project's design doc or tokens change in the same work. Screens the request did not name get what the shared parts give them, and the rest of their move is listed and offered. A page that breaks the rule alone, or a screen left on the old standard and not listed, is a defect. |
| VIS13 | recommended | The look belongs to this product: its subject, its readers, and the tone they expect. A gradient, shadow, illustration, or animation that would suit any product equally, and helps no reader here, is left out. |

## Evidence

VIS1: the reader and the decision, with the source. VIS2: a screenshot and what the eye meets first, second, and third. VIS3: the list of facts with present form and proposed form. VIS4: the text each visual replaces. VIS5: the scale, the gaps, and the field behind each value. VIS6: each colour and its job. VIS7: the scale and the values outside it. VIS8: the groups and how each is marked. VIS9: the component and every place that uses it. VIS10: the list from before, checked against the new screen. VIS11: the widths, themes, and data tried, and the measured contrast. VIS12: the four parts, and the changed doc or token file. VIS13: the product trait each notable choice comes from.
