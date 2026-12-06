from ..functions.getJsonContent import getJsonContent


def sort_by_multiple(table_name, sort_keys):
    """
    Sort a table by multiple fields.
    
    Args:
        table_name (str): Target table
        sort_keys (list): List of dicts like [{"field": "name", "reverse": False}, ...]
    
    Returns:
        list: Sorted table data
    """
    table_data = getJsonContent(table_name)
    
    sorted_data = list(table_data)
    
    # Sort from the last key to the first. Python's sort is stable, so this
    # gives a correct multi-field order with a per-field reverse flag.
    for key in reversed(sort_keys):
        sorted_data.sort(key=lambda x: x.get(key["field"]), reverse=key.get("reverse", False))
    
    return sorted_data
