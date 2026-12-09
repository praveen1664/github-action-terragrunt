import argparse
import json
import os
import subprocess

terragrunt_dir = ''
terragrunt_cmd = ''
pipeline_dir = ''

def init():
    print("Initializing...")
    parser = argparse.ArgumentParser(description='Terragrunt generator')
    parser.add_argument('-r', '--root', required=True, help='Path to terragrunt root folder')
    parser.add_argument('-d', '--dir', required=False, help='Path to directory with pipeline templates', default=os.getcwd())
    parser.add_argument('-c', '--cmd', required=False, help='Terragrunt command to run', default='plan')
    args = parser.parse_args()
    global terragrunt_dir, terragrunt_cmd, pipeline_dir
    terragrunt_dir = args.root
    terragrunt_cmd = args.cmd
    pipeline_dir = args.dir

def main():
    print("Hello World")

    with open(os.path.join(pipeline_dir, 'cicd-static.yaml'), 'r') as f:
        file_static = f.read()

    with open(os.path.join(pipeline_dir, 'cicd-dynamic-aws.yaml'), 'r') as f:
        file_dynamic_aws = f.read()

    with open(os.path.join(pipeline_dir, 'cicd-dynamic-gcp.yaml'), 'r') as f:
        file_dynamic_gcp = f.read()

    with open(os.path.join(pipeline_dir, 'cicd-dynamic-ovh.yaml'), 'r') as f:
        file_dynamic_ovh = f.read()

    with open(os.path.join(pipeline_dir, 'cicd-dynamic-saas-artifactory.yaml'), 'r') as f:
        file_dynamic_saas_artifactory = f.read()

    with open(os.path.join(pipeline_dir, 'cicd-dynamic-saas-googleworkspace.yaml'), 'r') as f:
        file_dynamic_saas_googleworkspace = f.read()

    with open(os.path.join(pipeline_dir, 'cicd-dynamic-saas-infisical.yaml'), 'r') as f:
        file_dynamic_saas_infisical = f.read()

    stacks = get_changed_stacks()
    print("Changed Stacks:")
    print(stacks)
    pipeline = file_static
    for stack in stacks:
        dependencies = get_dependencies(stacks, stack)
        print(dependencies)
        match stack.split("/")[0]:
            case 'aws':
                pipeline += file_dynamic_aws
            case 'gcp':
                pipeline += file_dynamic_gcp
            case 'ovh':
                pipeline += file_dynamic_ovh
            case 'saas':
                match stack:
                    case 'saas/artifactory':
                        pipeline += file_dynamic_saas_artifactory
                    case 'saas/googleworkspace':
                        pipeline += file_dynamic_saas_googleworkspace
                    case 'saas/infisical':
                        pipeline += file_dynamic_saas_infisical
            case _:
                print(f"Unknown stack type: {stack}")
                exit(1)

        pipeline = (pipeline
                    .replace('%stack%', stack)
                    .replace('%cmd%', terragrunt_cmd)
                    .replace('%needs%', json.dumps(dependencies)))
    print(pipeline)
    # Write the pipeline to a file
    output_file = os.path.join('.github/workflows/dynamic-pipeline.yaml')
    with open(output_file, 'w') as f:
        f.write(pipeline)
    print(f"Pipeline written to {output_file}")

def get_changed_stacks() -> list:
    result = subprocess.run(['terramate', 'list', f'--chdir={terragrunt_dir}', '--changed'], stdout=subprocess.PIPE)
    print(result.stdout.decode('utf-8'))
    return result.stdout.decode('utf-8').strip().split('\n')

def get_dependencies(stacks: list[str], stack: str) -> list:
    result = subprocess.run(['terragrunt', 'find', '--dependencies', '--format=json'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=f'{terragrunt_dir}/{stack}')
    output = json.loads(result.stdout.decode('utf-8'))
    if 'dependencies' in output[0]:
        dependencies = []
        for dependency in output[0]['dependencies']:
            path = os.path.normpath(os.path.join(stack, dependency))
            if path in stacks:
                dependencies.append(path)
        return dependencies
    return []

if __name__ == "__main__":
    init()
    main()
