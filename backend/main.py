from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
import networkx as nx

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Node(BaseModel):
    id: str
    type: str
    data: Dict

class Edge(BaseModel):
    id: str
    source: str
    target: str

class Pipeline(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

class PipelineResponse(BaseModel):
    num_nodes: int
    num_edges: int
    is_dag: bool

@app.get("/")
def health():
    return {"status": "Backend running"}

@app.post("/pipelines/parse", response_model=PipelineResponse)
async def parse_pipeline(pipeline: Pipeline):
    node_ids = {node.id for node in pipeline.nodes}

    for edge in pipeline.edges:
        if edge.source not in node_ids or edge.target not in node_ids:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid edge reference: {edge.source} -> {edge.target}"
            )

    G = nx.DiGraph()
    G.add_nodes_from(node_ids)

    for edge in pipeline.edges:
        G.add_edge(edge.source, edge.target)

    return {
        "num_nodes": len(node_ids),
        "num_edges": len(pipeline.edges),
        "is_dag": nx.is_directed_acyclic_graph(G)
    }
