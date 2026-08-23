# Friend X-Ray Model Integration Slot

This folder is intentionally reserved for the incoming X-ray model. The active X-ray screen is disabled until an approved model and its integration adapter are added.

When the model is ready:

1. Place its model artifact and any required metadata in this folder.
2. Update `ml/imaging/xray_classifier.py` to load that artifact and perform inference using the friend's required preprocessing.
3. Return the response fields defined by `ImageScreeningResponse` in `backend/app/schemas/surveillance.py`.
4. Make `is_cnn_available()` return `True` only after a successful model load.
5. Add or update tests, then validate the API before enabling the upload interface.

Do not use the archived legacy checkpoint as the active model unless the project owner explicitly decides to restore it.
