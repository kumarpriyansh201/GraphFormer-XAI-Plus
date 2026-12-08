# GraphFormer-XAI+ backend

The API is intentionally lightweight for the university demonstration. It scans the repository at runtime for checkpoints, datasets, and recorded predictions. The current repository contains none, so responses use `illustrative_demo` mode and explicitly mark simulated values as non-inference.

Run from the project root:

```powershell
"C:/Users/Priyanshu Kumar/AppData/Local/Programs/Python/Python314/python.exe" -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```
