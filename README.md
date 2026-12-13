<div align="center">
 
# 🌲 Pinecone Index Setup (Python)
 
### Connect to Pinecone and create your first cloud vector index in two small scripts, ready for embeddings, semantic search and RAG projects.
 
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pinecone](https://img.shields.io/badge/Pinecone-Vector%20Database-1C17FF)
![SDK](https://img.shields.io/badge/Pinecone%20SDK-v10-2E8B57)
![Level](https://img.shields.io/badge/Level-Beginner-2E8B57)
 
</div>
 
---
 
## 📑 Table of Contents
 
- [✨ What You'll Learn](#-what-youll-learn)
- [🧠 What Is Pinecone?](#-what-is-pinecone)
- [📂 Project Structure](#-project-structure)
- [🚀 Getting Started (Step by Step)](#-getting-started-step-by-step)
- [🗂️ The Index You Create](#️-the-index-you-create)
- [⚙️ Customising the Project](#️-customising-the-project)
- [🧯 Troubleshooting](#-troubleshooting)
- [📌 Known Limitations](#-known-limitations)
- [🗺️ Next Steps](#️-next-steps)
- [📄 License](#-license)
 
---
 
## ✨ What You'll Learn
 
| | Skill | Script |
|---|---|---|
| 🔑 | Connect to Pinecone safely with an API key from `.env` | `pinecone_connect_cli.py` |
| 📋 | List your existing indexes | `pinecone_create_index_cli.py` |
| 🏗️ | Create a vector index only if it doesn't exist yet | `pinecone_create_index_cli.py` |
 
---
 
## 🧠 What Is Pinecone?
 
**Pinecone** is a cloud **vector database**. AI embedding models turn text into lists of numbers (vectors) that capture meaning. Pinecone stores those vectors online and quickly finds the ones closest to a question's vector. This is the engine behind semantic search and RAG (Retrieval-Augmented Generation) chatbots.
 
```mermaid
flowchart LR
    T["📝 Your text"] --> E["🔢 Embedding model"]
    E --> V["Vectors"]
    V --> P[("🌲 Pinecone index<br/>stored in the cloud")]
    Q["❓ A question"] --> QE["🔢 Embed the question"]
    QE --> P
    P --> R["🏆 Closest matches"]
```
 
**This project covers the first step only:** getting connected and creating the empty index that will hold your vectors.
 
> 💡 A local database such as Chroma lives on your computer and is often rebuilt each run. A Pinecone index is stored online, so your data is kept between runs and can be shared by several apps.
 
---
 
## 📂 Project Structure
 
```text
pinecone-index-setup/
├── pinecone_connect_cli.py         # 🔌 Connects to Pinecone with your API key
├── pinecone_create_index_cli.py    # 🏗️ Creates a vector index (if it doesn't exist)
├── requirements.txt                # 📋 Dependencies
├── .env                            # 🔑 Your API key (create this yourself, never upload it)
├── .gitignore                      # 🚫 Keeps .env out of GitHub
├── LICENSE                         # 📄 MIT License
└── README.md
```
 
---
 
## 🚀 Getting Started (Step by Step)
 
### ✅ Prerequisites
 
- **Python 3.10 or newer.** The Pinecone SDK version used here requires it.
- **pip**
- A **Pinecone account and API key** from [pinecone.io](https://www.pinecone.io)
 
---
 
### Step 1 · Get the project
 
```bash
git clone <your-repository-url>
cd pinecone-index-setup
```
 
Or download the ZIP and extract it.
 
---
 
### Step 2 · Create a virtual environment
 
**Windows (PowerShell)**
 
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```
 
**macOS / Linux**
 
```bash
python3 -m venv .venv
source .venv/bin/activate
```
 
✅ You should see `(.venv)` at the start of your prompt.
 
---
 
### Step 3 · Install dependencies
 
Create a file named `requirements.txt` with these lines:
 
```text
pinecone>=10
python-dotenv
```
 
Then install:
 
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
 
> The scripts use the newer **Pinecone SDK version 10** (`pc.indexes.create(...)`). Older tutorials use a different style, such as `pc.create_index(...)`.
 
---
 
### Step 4 · Add your API key 🔑
 
1. Sign in to the Pinecone console and create an **API key**.
2. Create a file named **`.env`** in the project folder with this one line:
 
```env
PINECONE_API_KEY=your_pinecone_key_here
```
 
- No quotes and no spaces around `=`.
- The file name starts with a dot and has no other extension (not `.env.txt`).
 
> 🔒 **Never upload `.env` to GitHub.** Add it to `.gitignore` first (see the Troubleshooting section).
 
---
 
### Step 5 · Test the connection 🔌
 
```bash
python pinecone_connect_cli.py
```
 
**You should see:** `pinecone ready:` followed by the client object.
 
> ℹ️ This script only creates the client. It does **not** contact Pinecone, so it can't tell you whether your key is correct. The next step does.
 
---
 
### Step 6 · Create the index 🏗️
 
```bash
python pinecone_create_index_cli.py
```
 
**What it does:**
 
1. Connects to Pinecone and lists your existing indexes.
2. If `sumonta-pinecone-index` isn't in the list, it creates it. This can take a short while.
3. Prints `INDEX IS READY` when finished.
 
Running it again is safe: if the index already exists, it skips the creation.
 
---
 
### Step 7 · See your index
 
Open the Pinecone console in your browser. Your new index should be listed with its name, size and region.
 
---
 
## 🗂️ The Index You Create
 
| Setting | Value | What it means |
|---|---|---|
| **Name** | `sumonta-pinecone-index` | Lowercase letters, numbers and hyphens only. |
| **Vector field** | `embedding` | The field where each document's vector is stored. |
| **Dimension** | `1536` | How many numbers each vector has. |
| **Metric** | `cosine` | Compares vectors by direction, the usual choice for text meaning. |
| **Type** | Managed (serverless) | Pinecone runs and scales it for you. |
| **Cloud and region** | AWS, `us-east-1` | Where the index is hosted. |
 
> ⚠️ **Dimension must match your embedding model.** OpenAI's `text-embedding-3-small` produces 1,536 numbers by default, so it fits this index. If you use a model or setting that produces a different size, create a new index with that size. The dimension can't be changed later.
 
### How the creation code works
 
```python
pc.indexes.create(
    name="sumonta-pinecone-index",
    schema={
        "fields": {
            "embedding": {"type": "dense_vector", "dimension": 1536, "metric": "cosine"}
        }
    },
    deployment={"deployment_type": "managed", "cloud": "aws", "region": "us-east-1"},
)
```
 
- **`schema`** describes what the index stores (a dense vector field and its settings).
- **`deployment`** says where and how it runs.
 
---
 
## ⚙️ Customising the Project
 
| What to change | Where |
|---|---|
| **Index name** | `index_name = "..."` in `pinecone_create_index_cli.py` |
| **Vector size** | `"dimension": 1536` |
| **Similarity metric** | `"metric": "cosine"` (other options exist, such as dot product) |
| **Cloud and region** | `"cloud": "aws"` and `"region": "us-east-1"` |
| **Protect from deletion** | Add `deletion_protection="enabled"` to `pc.indexes.create(...)` |
 
### Deleting an index you no longer need
 
```python
pc.indexes.delete("sumonta-pinecone-index")
```
 
> 💰 Check your Pinecone plan and usage, and delete indexes you don't need.
 
---
 
## 🧯 Troubleshooting
 
| Problem | Fix |
|---|---|
| `401` / unauthorized error | Check `PINECONE_API_KEY` in `.env`: no quotes, no spaces, and the key is active in the Pinecone console. |
| The key seems missing (`None`) | Make sure `.env` is in the project folder and isn't named `.env.txt`. |
| `AttributeError: 'Pinecone' object has no attribute 'indexes'` | Your SDK is too old. Run `pip install --upgrade pinecone`. |
| `pip install pinecone` fails or installs an old version | Your Python is older than 3.10. Upgrade Python. |
| `ModuleNotFoundError: No module named 'dotenv'` | Run `pip install python-dotenv`. |
| Invalid index name | Use lowercase letters, numbers and hyphens only. |
| Index limit or plan error | Your plan may limit how many indexes you can have. Delete an unused one or check your plan. |
| Code from an older tutorial doesn't work | It likely uses the older API (`pc.create_index`, `pc.Index`). This project uses `pc.indexes.create` and `pc.index`. |
 
### Keep your key private (`.gitignore`)
 
Create a `.gitignore` file containing:
 
```text
.venv/
__pycache__/
*.pyc
.env
```
 
---
 
## 📌 Known Limitations
 
- 🧱 **Setup only.** The scripts create an empty index. They don't upload or search any data yet.
- 🔌 **The connect script doesn't validate the key.** Only the index script talks to Pinecone.
- 🏷️ **Fixed settings.** The index name, region and size are written directly in the script.
- 📄 **Document index.** An index created with a `schema` is read and written through `index.documents`. Tutorials and libraries built for the older vector calls (`index.upsert`, `index.query`) may need adjusting.
- 🧪 **No error handling.** A wrong key or network problem stops the script with a traceback.
- 🎓 This is a learning project, not a production setup.
 
---
 
## 🗺️ Next Steps
 
- [ ] Embed some text with OpenAI embeddings and **upload** it to the index
- [ ] Write a script that **searches** the index with a question
- [ ] Add **metadata** (such as source or page number) to each stored document
- [ ] Connect the index to a **RAG chatbot** with LangChain
- [ ] Read the index name and region from `.env` instead of the code
- [ ] Add a script that **lists and deletes** indexes
 
---
 
## 📄 License
 
This project is licensed under the [MIT License](LICENSE).
 
---
 
<div align="center">
 
**Built for learning 🎓 · Powered by Pinecone 🌲 · Your first step to semantic search 🔎**
 
⭐ If this project helped you, consider giving it a star!
 
</div>
 
