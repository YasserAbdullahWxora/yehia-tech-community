# Yehia Tech — Community mockups

Clickable HTML mockups for the Community MVP (PRD draft in Notion: "Community MVP — Plan").

| File | What |
|---|---|
| `community-mvp.html` | Learner page `/community` (Arabic, RTL): channels, public profiles `/u/<handle>`, public badge pages, Q&A feed with inline answers, full question page (SEO preview), leaderboard copy + community additions, badges & unlock animation, notifications and account dropdowns |
| `admin-community.html` | Admin `/admin/community` (English): replies to me, challenges, channels & access, moderation, announcements, settings (notifications, SEO, XP & badges) |

Open either file in a browser. The debug bar at the bottom toggles notes, badges gallery, SEO panel, team online, guest, learner/admin and dark mode.

## Editing

Edit `src/*.src.html`, then run:

```bash
python3 build.py
```

It inlines `assets/` into the root HTML files so each one works on its own.
