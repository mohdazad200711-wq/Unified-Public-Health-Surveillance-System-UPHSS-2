# Friend NLP Model Integration Slot

This folder is reserved for the incoming NLP model. The active pharmacovigilance text-analysis screen is disabled until an approved replacement model and its integration adapter are added.

When the model is ready:

1. Place its artifact, tokenizer/vocabulary files, labels, and metadata in this folder.
2. Update `ml/nlp/adverse_event_detector.py` to load the model and run its required text preprocessing.
3. Return the response fields defined by `AdverseEventAnalyzeResponse` in `backend/app/schemas/surveillance.py`.
4. Make `is_nlp_available()` return `True` only after a successful model load.
5. Add or update tests with authorised, de-identified examples before enabling the text-analysis interface.

Do not use the archived legacy rule-based module as the active model unless the project owner explicitly decides to restore it.
