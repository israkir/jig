---
name: improve-design
description: "Redesigns a page, component, or design system so each panel answers its question: charts over text, layout, colour, type. Use when the user wants a better look, a restyle, or clearer data."
license: GPL-2.0
metadata:
  version: "1.5.0"
  category: build
---

# Improve the design

The result is a screen that people understand faster and like more, that does everything it did before, and that leaves the project's design standard better than it was.

Read `references/visual-contract.md`, the standard. The project's own conventions are the starting point and not the limit: follow them by default, add a new concept when the reader's gain justifies it, and change a convention when it is justified and the user approves.

## Content first, then layout

Most of the work is inside the panels: what each one tells the reader, and whether its form lets them see it. Widths, themes, contrast, and overflow are a gate the finished design must pass. They are not the redesign, and a screen that only fits better is not improved.

A page is done when **every** panel on it has a verdict from the panel review (step 4, VIS30), and every panel marked rebuild or refine is built or waits for a named answer. One panel done well is a part of a page, and is reported as one.

## Spend effort where it counts

Every rule and every level is covered on every run. What is saved is repeated work, never a check.

- **Read once.** Read the standard in full at the start, then refer to rules by id. Search for names first, open together the files and parts that matter, and skip generated and vendored code. Open a file again only when it has changed or a detail is missing.
- **Write the context down once.** Keep the persona, the levels, the conventions, and the list of facts as short working notes in the conversation, and work from them in every later step.
- **Match depth to the request.** For one element, a line each on the product and the page is enough. For a page, go deep on all five levels, in every panel. When that is too much for one go, work panel by panel in order of gain and keep going. Do not narrow the request to the panel that looked worst.
- **Prove the design in one theme.** Themes share one layout and differ in their colour values, so work in the theme the user named, or the default one. Take screenshots of that theme only, and ask before you apply the design to the rest. If a theme has its own layout or components, say so and treat it as a separate screen.
- **Keep to about seven screenshots a screen.** Every width, theme, and case is still checked, in text first and in an image where the look matters.
   - Before, two: real data at a phone and a desktop width, in the chosen theme. On a long page, add what is needed to see each panel once, readable: a panel cannot be judged unseen.
   - After, up to five: the same two; one that holds the longest, the empty, and the missing value together, in different rows or panels; and one each for loading and error when their look changed.
   - Add one at a width between when the arrangement there differs from both ends, or fails (VIS29).
   - Add one when a text check finds a fault that has to be seen, or when a fix needs a second look. Say why in a few words.
   - Capture only the changed part when the rest of the page does not matter, at the lowest resolution that is still easy to read.
- **Measure in text what text can prove.** Values, contrast, sizes, overflow, focus order, and names come from the page's structure and computed styles, for every case at each width and theme, in one script where possible. Use an image for what only the eye can judge: order, balance, and whether a visual is understood at a glance.
- **Count the running text.** For each panel, count the words in view that stand in sentences, before and after, in one script. The count shows where to look first. It is not a verdict or a target: a script can miss a drawing, and a warning or a legal text stays however long it is. Look at the panel before you judge it.
- **Decide, then build.** Settle the form in the sketch, where a change is cheap. Make related edits together, check them in text as you go, and take the screenshots when the build is complete.
- **Report by exception.** Give the evidence for each rule with a finding or a change. Name the other rules in one line as checked and met, or as not applicable. This is for rules, not panels: the report names every panel with its verdict.

Do not save on the accuracy of values, the check that no fact or action was lost, keyboard and tap access, or the user's approval.

## Steps

1. **Learn the purpose.** From the product, its docs, and the code, write a few lines: the persona who opens this (VIS1), what they decide or do here, the needs they bring (VIS24), and the order in which they need the facts. Make every later judgement as that person: a ward nurse in the middle of a shift and a hospital's finance lead need different words for the same number. Ask only when the repository cannot tell you. Then read the context from the outside in, whatever the size of the request, because a part that is right alone can be wrong where it sits:
   - **Product:** what it is for, its subject and tone, its main journeys, and how its screens are organised.
   - **Page:** its job in the journey, where the reader comes from and goes next, and what they must see first.
   - **Panel or section:** the question it answers, and how it relates to the panels beside it.
   - **Component:** its job, its variants and states, the data it takes, and every place that uses it.
   - **Element:** each label, value, icon, and control: what it means, where its value comes from, and what it does.
2. **Learn the conventions.** Find the tokens, theme, shared components, icon and chart libraries, and any design, brand, or writing guide. Cover every side of the styling: colour, type, spacing, grid and breakpoints, borders, radius and shadow, icons, chart style, motion, states such as hover, focus, and disabled, and how styles are written and overridden in the code. Read two or three neighbouring screens in source, if there are any, and look at the closest one only when the source does not show how it looks. Tell apart a rule somebody chose from a habit that was only copied.
3. **Look at it running.** Check it at a phone width, a desktop width, and one between, or across the range the product supports, and in each theme the project has, with real data and with the longest, the empty, and the missing value, and in the loading and error states. Take the screenshots set out above, and check the rest in text. When the data has no such case, or a list has too few items to show how they line up, feed it in for the check and do not save it. Keep the screenshots for the comparison. With no way to see the screen, say that every judgement comes from source and is unproven.
4. **Judge it.** Go through the same levels, and fix a problem at the level that causes it: a crowded panel may be a page with the wrong order. When that level is outside the request, report it and offer the fix. List each fact and action on the screen with its present form and the form that suits it (VIS3). Choose each visual, and then its tool, by VIS23. List each explanation too, and decide whether it is removed, shortened, moved, or kept (VIS20). Mark each fact shown more than once (VIS21), and what should condense on a narrow screen (VIS22). Match each need to the part that serves it (VIS24), walk the main task from start to end as the persona (VIS25), and judge the place of each panel, across pages and in the page, and of each element in its panel (VIS26). For a part that repeats, write the one question it answers for each item, then decide which facts leave it (VIS27) and which need a form of their own (VIS28). Then check the rest of the standard.

   **Panel review.** Do this for each panel on the screen, as the persona with real data in front of them, and write one row each (VIS30):
   - the question it answers, in the reader's words;
   - the answer they get now, and what they must read, compare, or work out to get it;
   - what the figures mean that the panel does not say or show: normal or unusual, better or worse than what, how much it matters to this reader;
   - what each visual shows that its numbers do not, and the form that would show the answer sooner (VIS23);
   - the verdict: **rebuild**, **refine**, **merge or remove**, or **leave**. "Leave" needs the reason it already answers its question at a glance.

   When the screen serves several kinds of item, judge the panel for each kind. A panel that suits one kind may fail another.

   Give the cause and what it costs the reader, not taste: "the one tank that needs action looks like the other three", not "looks dated".
5. **Explore, then propose.** Before settling, think of two or three directions that differ in their idea and not in their styling: one that opens with the decision, one with what changed, one with a comparison, or one built on a picture that belongs to the subject. Look beyond the present layout, and to how other fields answer the same question. Put each in a line or two of text, judge them by the needs, the truth of the data, and the cost to build, and keep the best, with a good part of another when it fits. Say in one line why the others lost. For one element, one alternative is enough.

   Do this for each panel marked rebuild, and once for the page as a whole. Then take every change the panel review calls for, those with the greatest gain first, in three groups:
   - **Within the conventions.** Uses the tokens and components that exist, or adds a variant in the same style.
   - **Adds a concept.** A layout, element, or way of showing information the product does not have yet, justified by VIS14.
   - **Changes a convention.** Gives the five points of VIS12, and waits for approval.

   Look for both of the last two on purpose, and offer one whenever it would clearly beat the best result inside the rules. If nothing would, say so.

   Show the place, order, and form of each panel and what is in it in a sketch with real values, at each width where the order or arrangement differs, and give one line on why each visual has its form. When you are going on to build, send this as a short message and continue with the first two groups without waiting.
6. **Build it.** Change the token or shared component, not one page's copy of it. Keep the behaviour, the data, and the wording of actions. Start with the change that gives the reader the most, and go on until every panel marked rebuild or refine is done.
7. **Prove it.** Run the text checks again, take the second set of screenshots, look at them beside the first ones, and after a fix repeat only the ones it affects. Check just below and just above each breakpoint (VIS29), and each hover, focus, and selected state. Read each changed panel for five seconds as the persona and write the answer you got. If it is not the answer to the panel's question, or it came from the text and not the visual, change the form. Fix what is not better, and revert what you cannot fix. Use every action once, open everything that was condensed by tap and by keyboard, check every fact from step 4 is still there, read the screen as the persona and confirm they can still decide without the text you cut, and check the other screens that share what you changed, in text first and with a screenshot of any that moved. Run the project's verify command.
8. **Carry it to the other themes.** Shared layout and components reach every theme as soon as they change, so check the others in text now: contrast, and any colour that is fixed or missing. Until the user answers, a new colour token takes the nearest existing value in each of them, so that nothing is left broken. Show the finished theme, list the colour values each other theme needs, and ask for approval to apply them. After a yes, apply them and run the text checks again. Take a screenshot of another theme only when a check fails in a way that has to be seen, or when the user asks.

## When to stop and ask

- The user asked for an opinion, an assessment, or suggestions: stop after step 5.
- The user asked for the change: build the first two groups without waiting. Then ask about each changed convention, and about making a new concept a standard, in one message with the justification points and what you recommend. A general request for a new look is not approval. A request that names the convention to change is. On a no, the convention stays and the design works inside it.
- The product has more than one theme: finish one, then ask before setting colour values for the others (step 8).
- A panel would be better on another page, or two pages would be better merged or split: finish what stays on the screen in the request, then ask, with the need it serves, both pages before and after, and the links that change. Moving things within the screen needs no question.
- Always ask before adding a dependency, changing the logo or the brand colour's value, or removing a fact or action. Where the brand colour is used is an ordinary convention.

A change in what the screen does, and not how it shows it, is the shape-feature skill. When a need cannot be met without one, name the need, suggest the change in a line, and do not build it here. Broken behaviour or wrong values are the audit-frontend skill, except that a wrong label or value inside the part you redraw is corrected and reported, because a new visual must not repeat it.

## Report

Say what a reader can now see at once that they could not before. Name the persona you judged for, the needs now served better and those still not met, and any level of the context you could not learn. Then give the panel review as a short table: each panel, its question, its verdict, and what changed or why it was left. Then list what changed, the explanations removed or shortened and what shows their content now, the repeats merged, what condenses at which width, each concept added and why, each convention that changed with its five points and approval, where both are written down, each change still waiting for an answer, the themes done and those waiting for approval, the screens still to move, the screens and widths you looked at, and what you could not check.
