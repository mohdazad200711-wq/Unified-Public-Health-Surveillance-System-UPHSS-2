# UPHSS — Smart India Hackathon Demo Script

## Opening — 20 seconds

“Good morning judges. We are presenting UPHSS, the Unified Public Health Surveillance System. This current build demonstrates outbreak early warning in a human-supervised public-health command center, with documented integration paths for approved X-ray and NLP models.”

“The goal is not to replace doctors or public-health officers. The goal is to help them see earlier signals, prioritise review, and act with better context.”

## 1. Secure access and command centre — 30 seconds

1. Start the backend and frontend as described in the README.
2. Open `http://127.0.0.1:3000`.
3. Sign in with the configured demo administrator account.
4. Show the dashboard.

Say:

“The dashboard gives a single view of monitored zones, pending review alerts, recent predictions and surveillance trends. Access is now authenticated and actions are audit logged.”

## 2. Outbreak early warning — 55 seconds

1. Open **Outbreak Predictor**.
2. Select a zone, for example Zone-A (North).
3. Use elevated values for hospital admissions, fever reports, cough reports and wastewater signal.
4. Run the prediction.
5. Show the risk score, risk level and contributing signals.

Say:

“This module combines multiple early signals instead of relying on a single metric. It presents a risk level and the factors driving it. A high-risk result is placed in the review queue; it is not an autonomous public-health decision.”

## 3. Chest X-ray model integration slot — 20 seconds

1. Open **X-Ray Model Slot**.
2. Show the reserved model folder and the pending-integration status.

Say:

“The previous demo X-ray model has been archived and is not active in this build. The system keeps a documented integration slot so an approved external model can be added, tested and enabled without pretending that screening is available today.”

## 4. Pharmacovigilance NLP model integration slot — 20 seconds

1. Open **NLP Model Slot**.
2. Show the reserved model folder and pending-integration status.

Say:

“The previous demo NLP module has been archived and is not active in this build. The system keeps a documented integration slot so an approved external NLP model can be added, tested and enabled without pretending that clinical-text analysis is available today.”

## 5. Human review and governance — 45 seconds

1. Open **Review Queue** and show alert lifecycle actions.
2. Open **Model Governance**.
3. Show audit logs and model status labels.

Say:

“Every high-risk alert follows a human-in-the-loop workflow. The governance view makes the prototype status and limitations visible. We label the included data as synthetic and do not claim clinical deployment or validated patient outcomes.”

## Closing — 20 seconds

“UPHSS demonstrates a secure, explainable and human-supervised outbreak workflow, with safe extension points for future clinical AI modules. Our next step is integrating approved models and conducting a controlled pilot using de-identified data with public-health and clinical partners.”

## Presenter checklist

- Confirm the latest backend process is running before presenting.
- Run `python -m pytest -q` before the event.
- Use only the synthetic surveillance data included with this build.
- Do not claim clinical accuracy, diagnosis or real-world validation.
- Keep the browser zoom at 100% and close unrelated tabs.
