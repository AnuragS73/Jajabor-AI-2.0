
from pathlib import Path


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(
    r"C:\Users\AnuragS\OneDrive\PC - D drive\AI Projects\Jajabor-AI-2.0"
)


# ============================================================
# PROJECT DIRECTORY STRUCTURE
# ============================================================

PROJECT_STRUCTURE = {

    "agents": [
        "__init__.py",
        "common.py",
        "requirement_agent.py",
        "flight_agent.py",
        "rail_agent.py",
        "hotel_agent.py",
        "itinerary_agent.py",
        "final_agent.py",
    ],

    "tools": [
        "__init__.py",
        "http.py",
        "aviationstack_tool.py",
        "tavily_tool.py",
        "railway_tool.py",
        "hotel_tool.py",
    ],

    "schemas": [
        "__init__.py",
        "travel_schema.py",
        "flight_schema.py",
        "rail_schema.py",
        "hotel_schema.py",
        "itinerary_schema.py",
        "budget_schema.py",
        "knowledge_schema.py",
        "response_schema.py",
        "evaluation_schema.py",
    ],

    "prompts": [
        "__init__.py",
        "requirement_prompt.py",
        "flight_prompt.py",
        "rail_prompt.py",
        "hotel_prompt.py",
        "itinerary_prompt.py",
        "knowledge_prompt.py",
        "final_prompt.py",
        "evaluation_prompt.py",
    ],

    "workflow": [
        "__init__.py",
        "state.py",
        "nodes.py",
        "routing.py",
        "graph.py",
        "checkpoint.py",
    ],

    "knowledge_manager": [
        "__init__.py",
        "manager.py",
        "classifier.py",
        "extractor.py",
        "validator.py",
        "freshness.py",
        "deduplication.py",
        "coverage.py",
    ],

    "rag": [
        "__init__.py",
        "config.py",
        "chunking.py",
        "embeddings.py",
        "ingestion.py",
        "vector_store.py",
        "sql_retriever.py",
        "semantic_retriever.py",
        "hybrid_retriever.py",
        "pipeline.py",
    ],

    "database": [
        "__init__.py",
        "connection.py",
        "initialize.py",
    ],

    "database/sql": [
        "01_extensions.sql",
        "02_schemas.sql",
        "03_master_tables.sql",
        "04_transaction_tables.sql",
        "05_knowledge_tables.sql",
        "06_monitoring_tables.sql",
        "07_indexes.sql",
    ],

    "database/repositories": [
        "__init__.py",
        "flight_repository.py",
        "hotel_repository.py",
        "rail_repository.py",
        "destination_repository.py",
        "knowledge_repository.py",
        "cache_repository.py",
        "monitoring_repository.py",
        "evaluation_repository.py",
    ],

    "services": [
        "__init__.py",
        "llm_service.py",
        "flight_service.py",
        "hotel_service.py",
        "rail_service.py",
        "itinerary_service.py",
        "budget_service.py",
        "travel_service.py",
    ],

    "evaluation_ragas": [
        "__init__.py",
        "config.py",
        "metrics.py",
        "custom_metrics.py",
        "agent_evaluator.py",
        "retrieval_evaluator.py",
        "workflow_evaluator.py",
        "scoring.py",
        "dataset.py",
        "excel_export.py",
        "evaluate.py",
    ],

    "evaluation_ragas_result/baseline": [],

    "evaluation_ragas_result/experiments": [],

    "evaluation_ragas_result/comparison": [],

    "experiments": [
        "__init__.py",
        "experiment_config.py",
        "api_experiment.py",
        "rag_experiment.py",
        "model_experiment.py",
        "prompt_experiment.py",
        "experiment_runner.py",
    ],

    "monitoring": [
        "__init__.py",
        "api_monitor.py",
        "token_monitor.py",
        "latency_monitor.py",
        "retrieval_monitor.py",
        "cost_monitor.py",
    ],

    "frontend": [
        "__init__.py",
        "components.py",
        "travel_page.py",
        "knowledge_page.py",
        "evaluation_page.py",
    ],

    "utils": [
        "__init__.py",
        "airport_mappings.py",
        "station_mappings.py",
        "destination_mappings.py",
        "date_utils.py",
        "hash_utils.py",
        "retry_utils.py",
        "logger.py",
    ],

    "tests": [
        "__init__.py",
        "test_core.py",
    ],

    "notebooks": [],

    "data/reference": [],

    "logs": [],
}


# ============================================================
# ROOT LEVEL FILES
# ============================================================

ROOT_FILES = [
    "app.py",
    "backend.py",
    "config.py",
    "ingest.py",
    ".env.example"
]


# ============================================================
# PROJECT STRUCTURE GENERATOR
# ============================================================

def create_project_structure():

    print("\n" + "=" * 65)
    print("JajaborAI - PROJECT STRUCTURE GENERATOR")
    print("=" * 65)

    # Create root directory
    PROJECT_ROOT.mkdir(parents=True, exist_ok=True)

    created_directories = 0
    created_files = 0
    existing_files = 0

    # Create directories and their files
    for directory, files in PROJECT_STRUCTURE.items():

        folder_path = PROJECT_ROOT / directory

        if not folder_path.exists():
            folder_path.mkdir(parents=True, exist_ok=True)
            created_directories += 1
            print(f"\n[DIR] {directory}/")
        else:
            print(f"\n[EXISTS] {directory}/")

        # Create files inside directory
        for filename in files:

            file_path = folder_path / filename

            if not file_path.exists():

                file_path.touch()
                created_files += 1

                print(f"    [CREATED] {filename}")

            else:

                existing_files += 1
                print(f"    [EXISTS]  {filename}")

    # Create root-level files
    print("\nROOT FILES")

    for filename in ROOT_FILES:

        file_path = PROJECT_ROOT / filename

        if not file_path.exists():

            file_path.touch()
            created_files += 1

            print(f"[CREATED] {filename}")

        else:

            existing_files += 1
            print(f"[EXISTS]  {filename}")

    # Final summary
    print("\n" + "=" * 65)
    print("PROJECT STRUCTURE GENERATION COMPLETED")
    print("=" * 65)

    print(f"Project Location     : {PROJECT_ROOT}")
    print(f"Directories Created  : {created_directories}")
    print(f"Files Created        : {created_files}")
    print(f"Existing Files       : {existing_files}")

    print("=" * 65)


# ============================================================
# EXECUTION
# ============================================================

if __name__ == "__main__":

    create_project_structure()
