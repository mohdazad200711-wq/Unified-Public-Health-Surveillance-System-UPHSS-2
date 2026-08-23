# Unified Public Health Surveillance System (UPHSS)

## One-line pitch

UPHSS is an AI-assisted, human-supervised platform that provides outbreak early warning through one secure command centre, with reserved integration paths for approved X-ray and pharmacovigilance NLP models.

## Problem

Public-health teams often work across disconnected surveillance feeds, imaging workflows and adverse-event reports. This can delay risk visibility, make prioritisation difficult and increase manual review effort.

## Solution

UPHSS provides a single web dashboard with three connected decision-support modules:

1. **Outbreak early warning:** combines admissions, symptom counts, wastewater signal and environmental indicators to prioritise outbreak risk.
2. **Chest X-ray integration slot:** reserves a documented place for an approved external model; screening remains disabled until that model is integrated and validated.
3. **Pharmacovigilance NLP integration slot:** reserves a documented place for an approved external NLP model; clinical-text analysis remains disabled until that model is integrated and validated.

## What makes it innovative

- A production-minded outbreak workflow with controlled, testable extension points for future health-AI modules.
- Multi-signal risk explanation, not only a raw prediction score.
- Human-in-the-loop alert review, audit logging and role-based access.
- Safe prototype behaviour: no X-ray inference is offered while the replacement model is pending.
- A documented adapter and model folder make future X-ray integration controlled and testable.

## Technology stack

- **Frontend:** React, Vite, Tailwind CSS, Recharts and Leaflet.
- **Backend:** FastAPI, SQLAlchemy and SQLite for the demo.
- **Machine learning:** Random Forest for outbreak-risk prediction; reserved adapter for a future approved X-ray model.
- **NLP:** reserved adapter for a future approved pharmacovigilance NLP model.
- **Security:** JWT authentication, role-based access control, audit logging and CORS configuration.

## Prototype evidence

- 12 automated tests cover API, authentication, outbreak inference and safely disabled X-ray/NLP integration slots.
- The demo seeds 300 synthetic surveillance records across five monitored zones.
- The X-ray endpoint remains safely unavailable until the replacement model is integrated.

## Responsible AI statement

UPHSS is a student prototype built with synthetic demo data. It is not a diagnostic device and must not be used for treatment decisions or live patient records. All high-risk signals require public-health or clinical review. Any real-world pilot requires approved, de-identified data, validation, security review and stakeholder governance.

## Scale-up plan

1. Connect approved district-level surveillance, laboratory and hospital feeds.
2. Validate each model against representative, de-identified datasets.
3. Replace SQLite with managed PostgreSQL and deploy through an approved cloud or government environment.
4. Add multilingual workflows, notification escalation and district-level integrations.

## Team placeholders

- Team name: **[Add team name]**
- College: **[Add college name]**
- Team members: **[Add names and roles]**
- SIH problem statement ID: **[Add PS ID]**
