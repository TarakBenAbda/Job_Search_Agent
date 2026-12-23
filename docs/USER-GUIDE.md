# User guide

**English** · [Français](GUIDE-UTILISATEUR.md) · [Back to the README](../README.md)

1. [Setup, step by step](#setup-step-by-step)
2. [Your tracking site](#your-tracking-site)
3. [How offers are scored](#how-offers-are-scored)
4. [Applying](#applying)
5. [The daily refresh](#the-daily-refresh)
6. [Making it yours](#making-it-yours)
7. [Where your data lives](#where-your-data-lives)
8. [Updating or removing the agent](#updating-or-removing-the-agent)
9. [Common problems](#common-problems)

## Setup, step by step

**1. Access.** The agent tests Gmail, Google Drive and Chrome one by one. If one is missing, it tells you how to add it and goes on with what works. It then creates a folder named `Recherche d'emploi - Claude` in your Drive. Keep this name: the agent looks for it to resume where you left off.

**2. Profile.** Attach your CV and give your LinkedIn link. The agent sums up what it understood, then asks short groups of questions:

- the roles you want, and what you no longer want to do;
- places, remote work, industries, employers to target or avoid;
- salary, contract, availability, right to work;
- achievements, tools and languages, with your real level;
- confidentiality: whether your current employer knows, and who can be a reference;
- your priorities and deal-breakers.

"I don't know" is a fine answer. Read the resulting profile carefully: every CV and letter comes from it.

**3. Alerts.** The agent shows a list of LinkedIn searches. Once you approve it, it opens Chrome and creates the alerts. If LinkedIn asks you to sign in, you do it yourself. It doesn't touch your LinkedIn profile or "Open to Work".

**4. Tracking.** The agent creates your private site, reads up to ten postings and keeps three at most. Check the first CV and letter closely: your corrections apply to all the following ones.

**5. Routine.** Choose a time for the weekday refresh, or refuse and ask for one when you like.

## Your tracking site

| Element | Use |
| --- | --- |
| Coloured tiles | One per stage: to apply, submitted, next step, rejected, expired. Click one to see its offers |
| Orange buttons | What needs you: interviews to prepare, offers to choose, statuses to confirm |
| Card | Click the title to open it, or the score to see how it was calculated |
| Cards / Table | Switches the view; your choice is remembered |
| Job posting, CV, Cover letter | Opens each document. "Coming" means the link isn't there yet |
| Ask Claude to apply | Adds the offer to Claude's list. Nothing is sent at this point |
| Notes and history | Your notes, and every status change with its date |
| Export to Excel | Saves a copy of all your offers |

If an employer replies about an offer whose status you set yourself, Claude suggests the new status and you accept or ignore it.

## How offers are scored

Each criterion gets a mark from 0 to 100, with its reason. The total is their weighted average.

| Criterion | Starting weight | Question |
| --- | --- | --- |
| Job fit | 30% | Do you already do most of this job? |
| Career interest | 30% | Is it where you want to go? |
| Screening odds | 15% | Do you meet the mandatory requirements? |
| Learning | 15% | Will you gain useful skills? |
| Variety | 10% | Is the work varied? |

| Verdict | Meaning |
| --- | --- |
| Priority | 80 or more |
| Apply | 65 to 79 |
| Stretch | 50 to 64 with a strong career interest, or a mandatory requirement is missing |
| Set aside | Everything else, and every offer that hits a deal-breaker |

This is a decision aid, not a prediction. To change it: "Give more weight to learning" or "This mark is too low, here is why".

## Applying

1. Click **Ask Claude to apply** on the offers you like, or name them in the conversation.
2. Keep your computer and Chrome open, and say "Apply to the requested offers".
3. The agent checks that the offers are still open and shows the list, the documents and the delicate points.
4. After your approval, it fills in the forms. You handle sign-ins, new passwords and codes.
5. It marks an offer as submitted only when it sees a confirmation.

If you apply yourself, change the status to **Submitted** on the site.

## The daily refresh

It works even when your computer is off: it reads the emails, finds the postings, prepares the documents and updates the site. It never sends or submits anything. Without Chrome, some postings can't be read or confirmed as open; they are marked **Check if still open** or left for your next conversation.

If the task asks for approval at every action, open **Scheduled** in Claude, edit the task and review its permissions. You can also refuse the routine and say "Refresh my offers".

## Making it yours

Just ask:

- "Write my letters in a warmer tone"
- "Use my own CV layout" (attach the Word file)
- "Add this job board, it sends me alerts by email"
- "Translate my site into Spanish"
- "I don't want a site, only the CVs"

## Where your data lives

| Data | Place |
| --- | --- |
| Profile, salary, standard answers | Your Google Drive, document `00 - Profil` |
| Progress, alerts, log | Your Google Drive, document `01 - État courant` |
| CVs and letters | Your Google Drive, one numbered folder per offer |
| Offers, scores, notes | Your private site, in your Claude account |

Don't make the site public. If you share it, choose people by name.

## Updating or removing the agent

**Update:** download the [latest version](https://github.com/TarakBenAbda/Job_Search_Agent/releases/latest), open the skill in Claude's **Plugins** page, and upload the new version from its three-dot menu. Your profile, offers and documents are not affected. An existing site keeps its current look; ask "Update my site to the new version, keeping my data".

**Remove:** delete the daily task in **Scheduled**, then the skill in **Plugins**. Delete your site and Drive folder only if you no longer need your data. Alerts are deleted in LinkedIn.

## Common problems

| Problem | Solution |
| --- | --- |
| The welcome message doesn't appear | New conversation, then "Use the agent-recherche-emploi skill" |
| The file is refused | Check that it is still a `.skill` file and wasn't unzipped |
| "Data unavailable" on the site | Open it while signed in to your Claude account, then reload |
| No offers | The first alerts can take a day. Then check that they reach the connected Gmail address |
| Almost everything is set aside | Ask which criteria block the most, and relax one |
| The agent starts over | Check that the Drive folder still has its original name |
| A sign-in or a "not a robot" check | Do it yourself, then tell Claude to continue |
| You reached your Claude usage limit | Wait for the reset, then "Resume my job search agent" |
