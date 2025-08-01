import os

from DspyModules.ErrorResolverModule import ErrorResolverModule
from DspyModules.QueryGeneratorModule import QueryGenerator
from DspyModules.ReportRequestExtractorModule import ReportRequestExtractor

def _get_model_path(model_filename: str) -> str:
    """
    Get the full path to a model file in the optimized_programs directory.
    
    Args:
        model_filename: The name of the model file (e.g., 'error_resolver_model.pkl')
    
    Returns:
        The full normalized path to the model file
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(base_dir, "..", "..", "OptimizedPrograms", model_filename)
    return os.path.normpath(model_path)

def load_optimized_error_resolver_program() -> ErrorResolverModule:
    """
    Load optimized programs from the 'OptimizedPrograms' directory.
    """
    loaded_program = ErrorResolverModule()
    model_path = _get_model_path("error_resolver_model.pkl")
    loaded_program.load(path=model_path)

    return loaded_program


def load_optimized_query_generator_program() -> QueryGenerator:
    """
    Load optimized programs from the 'OptimizedPrograms' directory.
    """
    loaded_program = QueryGenerator()
    model_path = _get_model_path("query_generation_module.pkl")
    loaded_program.load(path=model_path)

    return loaded_program

def load_optimized_report_request_extractor_program() -> ReportRequestExtractor:
    """
    Load optimized programs from the 'OptimizedPrograms' directory.
    """
    loaded_program = ReportRequestExtractor()
    model_path = _get_model_path("report_request_extractor.pkl")
    loaded_program.load(path=model_path)

    return loaded_program