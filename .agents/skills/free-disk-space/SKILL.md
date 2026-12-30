---
name: free-disk-space
description: "Frees disk space on a machine: caches, build output, containers, local models, coding agents' data, duplicates. Use when the user asks what fills the disk or to clear these. For unused files in one project, use clean-project."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: build
---

# Free disk space

The result is more free space, with nothing lost that the user would miss. The standard is `references/disk-contract.md`. Read it first. **Nothing is removed before the user says yes to it, caches included.** A request to clean up is a request for the list. When the user names one place, look at that place only.

1. **Measure (DSK1).** Note the free and used space. Start from the whole disk and go into the largest folders until most of the used space is explained, because shared application folders outside the home folder can be the largest. Change nothing.
2. **Look inside (DSK2 to DSK4).** For each large item, find out what it is, who owns it, and what uses it now. Read names, sizes, dates, and record types. Do not print conversations or secrets.
3. **Sort.** Use the table of places in the standard. Each item is *rebuildable*, *a duplicate* with proof (DSK5), *history or data*, *a backup* (DSK6), or *in use*. What you cannot place is data.
4. **Ask (DSK7, DSK8).** Send a numbered list of what you suggest removing: the path, the size, what is lost, and how it comes back. The first message holds only what can be rebuilt. Under it, list what you would leave and why, and what frees space without removing: trimming, moving, or a setting inside an application. Say that removal is permanent. End with one question that names the items, and wait.
5. **Remove (DSK9 to DSK11).** Only what got a yes. Check again right before each removal that it is not in use and has not changed.
6. **Check (DSK12).** Measure again, and confirm that what was running still runs and what you kept is still there.

Then offer the next group, one message and one question each. Containers, history, data, and backups come after everything else that can be rebuilt, and only when the user wants to go on.

Stop and ask when an item turns out to hold something you did not list, or when a removal reaches further than what you showed. When the user asked only what takes the space, stop after step 3. When there is nobody to answer, remove nothing and give the list.

Report the free space before and after, each item removed with its size, what will be slower or must be installed again, what grows back by itself, and what was left and why. When what is left would free little compared with the free space, say so: keeping a second copy is often worth more.
