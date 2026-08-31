import json
from datetime import datetime, timedelta

# Simulate an inventory of SPFx components in a Microsoft 365 environment.
# In a real scenario, this data would be gathered from SharePoint tenant APIs,
# solution packages, or a custom discovery process.
SPFX_INVENTORY = [
    {
        "id": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
        "name": "MyCustomWebPart",
        "type": "WebPart",
        "version": "1.12.1",
        "status": "Active",
        "last_updated": (datetime.now() - timedelta(days=365)).isoformat(),
        "description": "A custom web part for displaying company news."
    },
    {
        "id": "b2c3d4e5-f6a7-8901-2345-67890abcdef0",
        "name": "ListFormatterExtension",
        "type": "ApplicationCustomizer",
        "version": "1.15.2",
        "status": "Active",
        "last_updated": (datetime.now() - timedelta(days=90)).isoformat(),
        "description": "Customizes list view rendering."
    },
    {
        "id": "c3d4e5f6-a7b8-9012-3456-7890abcdef01",
        "name": "HeaderFooterLibrary",
        "type": "LibraryComponent",
        "version": "1.14.0",
        "status": "Active",
        "last_updated": (datetime.now() - timedelta(days=180)).isoformat(),
        "description": "Shared library for header/footer functionality."
    },
    {
        "id": "d4e5f6a7-b8c9-0123-4567-890abcdef012",
        "name": "DeprecatedWebPart",
        "type": "WebPart",
        "version": "1.10.0",
        "status": "Deprecated",
        "last_updated": (datetime.now() - timedelta(days=730)).isoformat(),
        "description": "Old web part, scheduled for removal."
    },
    {
        "id": "e5f6a7b8-c9d0-1234-5678-90abcdef0123",
        "name": "NewProjectExtension",
        "type": "ListViewCommandSet",
        "version": "1.16.1",
        "status": "Active",
        "last_updated": datetime.now().isoformat(),
        "description": "Command set for project management lists."
    }
]

def parse_version(version_str):
    """Helper to parse version strings for comparison."""
    try:
        return [int(x) for x in version_str.split('.')]
    except ValueError:
        return [0, 0, 0] # Fallback for malformed versions

def get_all_components():
    """Returns the complete SPFx inventory."""
    return SPFX_INVENTORY

def filter_by_type(component_type):
    """Filters SPFx components by their type."""
    return [comp for comp in SPFX_INVENTORY if comp["type"].lower() == component_type.lower()]

def identify_components_needing_review(min_version_for_review="1.14.0"):
    """
    Identifies components that might need review based on their version or status.
    This simulates the 'preparation guide' aspect of the article.
    """
    needs_review = []
    min_parsed_version = parse_version(min_version_for_review)

    for component in SPFX_INVENTORY:
        parsed_component_version = parse_version(component["version"])
        
        # Check for versions older than the specified minimum
        if parsed_component_version < min_parsed_version:
            needs_review.append({
                "component": component,
                "reason": f"Version {component['version']} is older than recommended {min_version_for_review}."
            })
        # Check for deprecated status
        elif component["status"].lower() == "deprecated":
            needs_review.append({
                "component": component,
                "reason": "Component is marked as Deprecated."
            })
    return needs_review

def summarize_inventory():
    """Provides a summary of the SPFx inventory."""
    total_components = len(SPFX_INVENTORY)
    types_count = {}
    for component in SPFX_INVENTORY:
        comp_type = component["type"]
        types_count[comp_type] = types_count.get(comp_type, 0) + 1
    
    active_components = len([c for c in SPFX_INVENTORY if c["status"].lower() == "active"])
    deprecated_components = len([c for c in SPFX_INVENTORY if c["status"].lower() == "deprecated"])

    summary = {
        "total_components": total_components,
        "components_by_type": types_count,
        "active_components": active_components,
        "deprecated_components": deprecated_components
    }
    return summary

if __name__ == "__main__":
    print("--- SPFx Inventory Management Simulation ---")
    print("\n1. Full Inventory:")
    for comp in get_all_components():
        print(f"  - {comp['name']} ({comp['type']}) - Version: {comp['version']}, Status: {comp['status']}")

    print("\n2. Components Needing Review (e.g., older than 1.14.0 or deprecated):")
    components_to_review = identify_components_needing_review("1.14.0") # Illustrates "preparation guide" by flagging old versions
    if components_to_review:
        for item in components_to_review:
            comp = item["component"]
            print(f"  - {comp['name']} (ID: {comp['id']}) - Reason: {item['reason']}")
    else:
        print("  No components identified for immediate review based on criteria.")

    print("\n3. Summary of Inventory:")
    inventory_summary = summarize_inventory()
    print(json.dumps(inventory_summary, indent=2))

    print("\n4. Web Parts Only:")
    web_parts = filter_by_type("WebPart")
    for wp in web_parts:
        print(f"  - {wp['name']} (Version: {wp['version']})")
