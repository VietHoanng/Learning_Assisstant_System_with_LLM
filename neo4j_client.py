from neo4j import GraphDatabase
import streamlit as st

@st.cache_resource
def get_driver():
    uri = st.secrets["NEO4J_URI"]
    user = st.secrets["NEO4J_USERNAME"]
    password = st.secrets["NEO4J_PASSWORD"]

    return GraphDatabase.driver(uri, auth=(user, password))

driver = get_driver()

def get_topics():
    query = """
    MATCH (t:Topic)
    RETURN t.id AS id, t.name AS name
    ORDER BY t.name
    """
    with driver.session() as session:
        return session.run(query).data()

def get_problems_by_topic(topic_id):
    query = """
    MATCH (:Topic {id: $topic_id})-[:HAS_PROBLEM]->(p:Problem)
    RETURN p.id AS id, p.name AS name, p.description AS description, p.example AS example
    ORDER BY p.name
    """
    with driver.session() as session:
        return session.run(query, topic_id=topic_id).data()
    
def get_solution(problem_id):
    query = """
    MATCH (:Problem {id: $problem_id})-[:HAS_SOLUTION]->(s:Solution)
    RETURN s.id AS id, s.explanation AS explanation
    """
    with driver.session() as session:
        result = session.run(query, problem_id=problem_id).data()
        return result[0] if result else None
    
    # === THÊM MỚI: Hàm lấy danh sách lỗi (Error Node) ===
def get_all_errors():
    query = """
    MATCH (e:Error)
    RETURN e.id AS id, e.name AS name, e.description AS description, e.example AS example
    ORDER BY e.name
    """
    with driver.session() as session:
        return session.run(query).data()


