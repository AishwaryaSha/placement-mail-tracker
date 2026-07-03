def merge_data(source1, source2):
    merged = {}
    
    for key in source1:
        if key in source2:
            merged[key] = {**source1[key], **source2[key]}
        else:
            merged[key] = source1[key]
    
    for key in source2:
        if key not in merged:
            merged[key] = source2[key]
    
    return merged

def save_merged_data(merged_data, output_file):
    with open(output_file, 'w') as f:
        for key, value in merged_data.items():
            f.write(f"{key}: {value}\n")

# Example usage
if __name__ == "__main__":
    source1 = {
        'email1': {'subject': 'Hello', 'body': 'This is a test email.'},
        'email2': {'subject': 'World', 'body': 'Another test email.'}
    }
    
    source2 = {
        'email2': {'subject': 'World', 'body': 'Updated content.'},
        'email3': {'subject': 'New Email', 'body': 'This is a new email.'}
    }
    
    merged_data = merge_data(source1, source2)
    save_merged_data(merged_data, 'merged_output.txt')