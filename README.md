# VectorShift Frontend Technical Assessment

**Author:** Manoj Choudhary
**Email:** [manojchoudhary7.in@gmail.com](mailto:manojchoudhary7.in@gmail.com)
**GitHub:** [manojchoudhary404](https://github.com/manojchoudhary404)

## Project Overview

This repository contains the solution for the **VectorShift Frontend Technical Assessment**. The project implements a **React frontend** integrated with a **FastAPI backend** to build a dynamic and reusable **pipeline builder**.

The main goals of the project are:

* Create a flexible **node abstraction** to simplify node creation.
* Improve the **Text Node logic** for dynamic variable handling.
* Apply modern **styling** using TailwindCSS and NextUI.
* Connect the frontend to a backend to validate and submit pipelines.

---

## Project Structure

```
/frontend   # React frontend
/backend    # FastAPI backend
```

---

## How to Run

### 1. Frontend

```bash
cd frontend
npm install
npm start
```

The frontend will be accessible at `http://localhost:3000`.

### 2. Backend

```bash
cd backend
uvicorn main:app --reload
```

The backend will run at `http://localhost:8000`.

---

## Part 1: Node Abstraction

A **reusable node abstraction** was implemented to allow easy creation of new node types with:

* Input and output handles
* Customizable fields (text inputs, dropdowns, etc.)
* Shared UI components for consistent design

### Nodes Implemented:

* Checkbox Node
* Color Picker Node
* Input Node
* String Concatenate Node
* Multiplier Node

This abstraction allows developers to add new nodes with minimal code duplication.

---

## Part 2: Styling

Styling was implemented using **TailwindCSS** and **NextUI** to provide a modern and clean interface.

### Key Features:

* Drag-and-drop pipeline builder
* Interactive components with smooth transitions and hover effects
* Visual cues for node connections

---

## Part 3: Text Node Logic

The **Text Node** has been enhanced to support:

1. **Dynamic Resizing** – adjusts width/height based on text input.
2. **Variable Detection** – automatically detects variables in the form `{{ variable }}` and generates input handles for them.

This ensures better usability and flexibility in pipeline creation.

---

## Part 4: Backend Integration

The frontend integrates with a **FastAPI** backend that validates pipeline submissions.

### Backend Responsibilities:

* Calculate the number of nodes and edges
* Check if the pipeline forms a **Directed Acyclic Graph (DAG)** using **NetworkX**
* Return results to the frontend for display

### Endpoint

```http
POST /pipelines/parse
```

#### Request

```json
{
  "nodes": [...],
  "edges": [...]
}
```

#### Response

```json
{
  "num_nodes": 5,
  "num_edges": 4,
  "is_dag": true
}
```

The frontend shows results via **React Toastify notifications**.

---

## Technologies Used

**Frontend:**

* React, React Flow
* NextUI, TailwindCSS
* Zustand (state management)
* React Toastify (notifications)

**Backend:**

* FastAPI
* NetworkX (DAG validation)

---

## Future Improvements

* Add more customizable node types
* Improve validation of user inputs in nodes
* Enhance error handling for pipeline submission
* Further enhance styling for a more polished UI

---

**Author:** Manoj Choudhary
**Email:** [manojchoudhary7.in@gmail.com](mailto:manojchoudhary7.in@gmail.com)
**GitHub:** [manojchoudhary404](https://github.com/manojchoudhary404)
