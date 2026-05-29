## Objective

The objective of this project is to understand Knowledge Graphs and implement a simple Knowledge Graph using Python.

## What is a Knowledge Graph?

A Knowledge Graph is a structured representation of knowledge where information is stored as entities and relationships.

Example:

Hyderabad ----hasPlace----> Charminar

Hyderabad ----hasFood----> Biryani

The graph stores information in the form of:

Subject → Predicate → Object

Example:

(Hyderabad, hasPlace, Charminar)

## Components of Knowledge Graph

### Entity

A real-world object.

Examples:

- Hyderabad
- Goa
- Charminar
- Biryani

### Relationship

Describes how entities are connected.

Examples:

- hasPlace
- hasFood

### Triple

A statement in the graph.

Example:

(Hyderabad, hasPlace, Charminar)

## Tools Used to Build Knowledge Graphs

### Neo4j

Graph database used to store and query graph data.

### Protégé

Ontology development tool.

### RDF

Resource Description Framework used for representing graph data.

### SPARQL

Query language used for RDF databases.

### GraphDB

Knowledge graph database platform.

## Working of the Program

1. User enters a city.
2. System searches the Knowledge Graph.
3. Tourist places are displayed.
4. Food recommendations are displayed.


## Input

City Name

## Output

- Tourist Places
- Food Recommendations

