# Changelog

## 3.0.1 — 2026-11-29

- The app is listed in the module registry: its AppConfig sets `is_volkanos = True`, so django-munin's
  `GET /api/munin/v2/` reports it under the key `getresponse`. Before, the registry left it out although it was
  installed.
