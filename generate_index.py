from pathlib import Path
import argparse
import yaml

def main(lab_database_path):

    # Go through all directories in the specified path
    for folder_path in Path(lab_database_path).rglob('*'):
        if folder_path.is_dir() and not folder_path.name.startswith('.'):
            # Output index file path
            output_file = lab_database_path / Path(f'{folder_path.name}.yaml')

            # First check if the output file already exists
            if output_file.exists():
                # Read the existing data from the output file                
                with open(output_file, 'r') as f:
                    output_dict = yaml.safe_load(f) or {}
            else:
                output_dict = {
                        'Local Database': {
                        'path': str(folder_path),
                        'type': 'folder',
                        'content': {}
                    }
                }

            # Go through all files in the specified directory
            for file_path in Path(folder_path).rglob('*'):
                if file_path.is_file() and not file_path.name.startswith('.'):
                    if file_path.suffix in ['.yaml', '.yml']:
                        output_dict['Local Database']['content'][str(file_path.stem)] = {
                            'path': f"{folder_path.name}/{file_path.name}"
                        }

            # Write the output dictionary to the specified YAML file
            with open(output_file, 'w') as f:
                yaml.dump(output_dict, f, default_flow_style=False, sort_keys=False)

if __name__ == '__main__':
    
    parser = argparse.ArgumentParser(description="Generate an index file for the project.")
    parser.add_argument('--lab_database_path', type=str, default='lab_database', help='Directory where the configurations are stored')
    args = parser.parse_args()

    lab_database_path = Path(args.lab_database_path)

    main(lab_database_path=lab_database_path)
