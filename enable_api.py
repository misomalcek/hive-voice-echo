from google.cloud import service_usage_v1

def enable_api(project_id, service_name):
    """
    Enables a specific API service for the given project.
    """
    client = service_usage_v1.ServiceUsageClient()
    
    # Format the name of the service
    name = f"projects/{project_id}/services/{service_name}"
    
    print(f"Enabling {service_name} for project {project_id}...")
    
    try:
        # Corrected: Create a request object
        request = service_usage_v1.EnableServiceRequest(name=name)
        operation = client.enable_service(request=request)
        # Wait for the operation to complete
        response = operation.result()
        print(f"Successfully enabled {service_name}")
    except Exception as e:
        print(f"Error enabling service: {e}")

if __name__ == "__main__":
    project_id = "953178742596"
    services = ["texttospeech.googleapis.com", "speech.googleapis.com"]
    for service_name in services:
        enable_api(project_id, service_name)
