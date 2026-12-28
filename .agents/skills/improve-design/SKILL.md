---
name: improve-design
description: "Improves how a page, component, or design system looks and shows information: layout, colour, type, charts over text. Use when the user wants a better look, a restyle, or data shown better."
license: GPL-2.0
metadata:
  version: "1.1.0"
  category: build
---

# Improve the design

The result is a screen that people understand faster and like more, that does everything it did before, and that leaves the project's design standard better than it was.

Read `references/visual-contract.md`, the standard. The project's own conventions are the starting point and not the limit: follow them by default, and add a new concept or change a convention when the reader's gain justifies it.

1. **Learn the purpose.** From the product, its docs, and the code, write three lines: who opens this, what they decide or do here, and the order in which they need the facts. For a component, list the places that use it. Ask only when the repository cannot tell you.
2. **Learn the conventions.** Find the tokens, theme, shared components, icon and chart libraries, and any design, brand, or writing guide. Open two or three neighbouring screens, if there are any. Tell apart a rule somebody chose from a habit that was only copied.
3. **Look at it running.** Take screenshots at a phone and a desktop width, and in each theme the project has, with real data and with the longest, the empty, and the missing value, and in the loading and error states. When the data has no such case, feed it in for the screenshot and do not save it. Keep them for the comparison. With no way to see the screen, say that every judgement comes from source and is unproven.
4. **Judge it.** List each fact and action on the screen with its present form and the form that suits it (VIS3). Then check the rest of the standard. Give the cause and what it costs the reader, not taste: "the one tank that needs action looks like the other three", not "looks dated".
5. **Propose.** Take the few changes that matter most, in three groups:
   - **Within the conventions.** Uses the tokens and components that exist, or adds a variant in the same style.
   - **Adds a concept.** A layout, element, or way of showing information the product does not have yet, justified by VIS14.
   - **Changes a convention.** Gives the four parts of VIS12.

   Look for both of the last two on purpose, and offer one whenever it would clearly beat the best result inside the rules. If nothing would, say so.

   Show the order and form of the new screen in a sketch with real values. When you are going on to build, send this as a short message and continue without waiting.
6. **Build it.** Change the token or shared component, not one page's copy of it. Keep the behaviour, the data, and the wording of actions. Start with the change that gives the reader the most.
7. **Prove it.** Take the same screenshots again and look at them beside the first ones. Fix what is not better, and revert what you cannot fix. Use every action once, check every fact from step 4 is still there, and open the other screens that share what you changed. Run the project's verify command.

## When to stop and ask

- The user asked for an opinion, an assessment, or suggestions: stop after step 5.
- The user asked for the change: build the first two groups without waiting. Build a changed convention too when the request allows new conventions, or when it alters no screen outside the request. Otherwise finish the rest, then ask about it in one message.
- Always ask before adding a dependency, changing the logo or the brand colour's value, or removing a fact or action. Where the brand colour is used is an ordinary convention.

A change in what the screen does, and not how it shows it, is the shape-feature skill. Broken behaviour or wrong values are the audit-frontend skill, except that a wrong label or value inside the part you redraw is corrected and reported, because a new visual must not repeat it.

## Report

Say what a reader can now see at once that they could not before. Then list what changed, each concept added and why, each convention that changed with its four parts, where both are written down, the screens still to move, the screens and widths you looked at, and what you could not check.
