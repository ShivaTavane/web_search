"""Test script to validate the AgentOps integration structure."""

import ast
import os


def validate_file_structure():
    """Validate that all required files exist with proper structure."""
    required_files = [
        "main.py",
        "web_search_agent.py", 
        "requirements.txt",
        ".env.example"
    ]
    
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ Missing file: {file}")
            return False
        else:
            print(f"✅ Found file: {file}")
    
    return True


def validate_main_py():
    """Validate main.py has proper AgentOps initialization."""
    try:
        with open("main.py", "r") as f:
            content = f.read()
        
        tree = ast.parse(content)
        
        # Check for agentops import
        has_agentops_import = any(
            isinstance(node, ast.Import) and 
            any(alias.name == "agentops" for alias in node.names)
            for node in ast.walk(tree)
        )
        
        if has_agentops_import:
            print("✅ main.py has agentops import")
        else:
            print("❌ main.py missing agentops import")
            return False
            
        # Check for agentops.init call
        has_init_call = any(
            isinstance(node, ast.Call) and
            isinstance(node.func, ast.Attribute) and
            isinstance(node.func.value, ast.Name) and
            node.func.value.id == "agentops" and
            node.func.attr == "init"
            for node in ast.walk(tree)
        )
        
        if has_init_call:
            print("✅ main.py has agentops.init() call")
        else:
            print("❌ main.py missing agentops.init() call")
            return False
            
        return True
        
    except Exception as e:
        print(f"❌ Error validating main.py: {e}")
        return False


def validate_agent_file():
    """Validate web_search_agent.py has proper decorator usage."""
    try:
        with open("web_search_agent.py", "r") as f:
            content = f.read()
            
        # Check for decorator imports
        required_imports = ["agent", "operation", "tool", "trace"]
        for imp in required_imports:
            if f"from agentops.sdk.decorators import" in content and imp in content:
                print(f"✅ Found {imp} decorator import")
            else:
                print(f"❌ Missing {imp} decorator import")
                return False
                
        # Check for decorator usage
        decorators = ["@agent", "@operation", "@tool", "@trace"]
        for decorator in decorators:
            if decorator in content:
                print(f"✅ Found {decorator} decorator usage")
            else:
                print(f"❌ Missing {decorator} decorator usage")
                return False
                
        return True
        
    except Exception as e:
        print(f"❌ Error validating web_search_agent.py: {e}")
        return False


def main():
    """Run all validation tests."""
    print("🔍 Validating AgentOps integration structure...\n")
    
    structure_valid = validate_file_structure()
    print()
    
    main_valid = validate_main_py()
    print()
    
    agent_valid = validate_agent_file()
    print()
    
    if structure_valid and main_valid and agent_valid:
        print("🎉 All validations passed! AgentOps integration is properly structured.")
        print("\n📝 Next steps:")
        print("1. Install AgentOps: pip install agentops")
        print("2. Get API key from https://www.agentops.ai/")
        print("3. Set AGENTOPS_API_KEY environment variable")
        print("4. Run: python main.py")
    else:
        print("❌ Some validations failed. Please check the errors above.")


if __name__ == "__main__":
    main()