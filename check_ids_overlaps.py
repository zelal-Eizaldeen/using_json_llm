import json
from pathlib import Path

def find_overlapping_ids(json_file_dict, json_file_list, out_path="overlapping_ids.json"):
    """
    Check overlap between patient IDs in two JSON files:
    - One file has a dict of {patient_id: {...}}
    - The other file has a list of IDs
    Save overlapping IDs into a JSON file.

    Args:
        json_file_dict (str): Path to JSON file containing dict with patient_id keys
        json_file_list (str): Path to JSON file containing list of IDs
        out_path (str): Path to save overlapping IDs JSON

    Returns:
        list: Overlapping IDs
    """
    # Load dict JSON
    with open(json_file_dict, "r") as f:
        dict_data = json.load(f)
    dict_ids = set(dict_data.keys())

    # Load list JSON
    with open(json_file_list, "r") as f:
        list_data = json.load(f)
    # Ensure it's a list, not dict
        if isinstance(list_data, dict):
             list_ids = set(list_data.keys())
        else:
            list_ids = set(list_data)
    # Find overlap
    overlap = sorted(list(dict_ids.intersection(list_ids)))
    # Save to JSON
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(overlap, f, indent=2)
    
    print(f"Saved {len(overlap)} overlapping IDs to {out_path}")
    return overlap


# Example usage (replace with actual file paths)
overlap = find_overlapping_ids("/projects/illinois/eng/cs/jimeng/zelalae2/scratch/RDMA/zilal_contribution/output_checkpoints/hpo/pass1/step3_match_hpo_102_context_output.json", "/projects/illinois/eng/cs/jimeng/zelalae2/scratch/RDMA/zilal_contribution/processed_ids_folder/non_overlapping_15_ids.json",
                               out_path='/projects/illinois/eng/cs/jimeng/zelalae2/scratch/RDMA/zilal_contribution/processed_ids_folder/missing_15_ids_phenotypes_data.json')
print("Overlapping IDs:", overlap[:10])  # print first 10 for preview

