"""
Generate and run tests using Groq test generator
"""
import argparse
import sys
import subprocess
from pathlib import Path

def run_pytest(test_file_path):
    """Run pytest on the generated test file"""
    print(f"\nRunning pytest on {test_file_path}...")
    print("=" * 60)
    
    try:
        # Run pytest with verbose output
        result = subprocess.run([
            sys.executable, '-m', 'pytest', 
            test_file_path, 
            '-v',           # Verbose output
            '--tb=short',   # Short traceback format
            '--no-header'   # No pytest header
        ], capture_output=True, text=True, timeout=30)
        
        # Print pytest output
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        # Check results
        if result.returncode == 0:
            print("All tests passed!")
            return True
        else:
            print(f"Tests failed (exit code: {result.returncode})")
            return False
            
    except subprocess.TimeoutExpired:
        print("Tests timed out (30s limit)")
        return False
    except FileNotFoundError:
        print("pytest not found. Install with: pip install pytest")
        return False
    except Exception as e:
        print(f"Error running pytest: {e}")
        return False

def main():
    """Main function with command-line argument parsing"""
    
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description="Generate pytest test cases using Groq and run them",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "file_path", 
        help="Path to the Python file containing the function"
    )
    parser.add_argument(
        "function_name", 
        help="Name of the function to test"
    )
    parser.add_argument(
        "--verbose", "-v", 
        action="store_true", 
        help="Enable verbose output"
    )
    parser.add_argument(
        "--no-run", 
        action="store_true", 
        help="Generate tests but don't run them"
    )
    
    args = parser.parse_args()

    # Validate file path
    if not Path(args.file_path).exists():
        print(f"Error: File '{args.file_path}' not found")
        sys.exit(1)
    
    print(f"Source File: {args.file_path}")
    print(f"Function: {args.function_name}")
    print(f"Verbose: {args.verbose}")
    print("-" * 60)
    
    try:
        # Step 1: Generate tests
        print(f"Step 1: Generating tests for '{args.function_name}'...")
        
        # Import and initialize the same way that works
        from test_generator_groq import TestGeneratorGroq
        gen = TestGeneratorGroq(verbose=args.verbose)
        result = gen.generate_tests(args.file_path, args.function_name)
        
        # Print the result for debugging
        if args.verbose:
            print(f"Generation result: {result}")
        
        if not result['success']:
            print(f"Test generation failed: {result['error']}")
            sys.exit(1)
        
        print(f"Generated {result['test_count']} test cases")
        print(f"Output file: {result['output_file']}")
        
        if args.no_run:
            print("\nGeneration complete (--no-run specified)")
            print(f"To run tests manually: pytest {result['output_file']} -v")
            return
        
        # Step 2: Run the generated tests
        print(f"\nStep 2: Running generated tests...")
        
        test_passed = run_pytest(result['output_file'])
        
        # Step 3: Summary
        print("\n" + "=" * 60)
        print("SUMMARY:")
        print(f"   Test file: {Path(result['output_file']).name}")
        print(f"   Test cases: {result['test_count']}")
        print(f"   Status: {'PASSED' if test_passed else 'FAILED'}")

        if test_passed:
            print(f"\nSuccess! All tests for '{args.function_name}' are working!")
        else:
            print(f"\nSome tests failed. Check the output above for details.")
            print("Common issues:")
            print("   - Function implementation doesn't match expected behavior")
            print("   - Import path issues")
            print("   - Test data doesn't match function logic")
        
        # Exit with appropriate code
        sys.exit(0 if test_passed else 1)
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure test_generator_groq.py is in the same directory")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    # Check if running without arguments
    if len(sys.argv) == 1:
        print("Usage: python test.py <file_path> <function_name> [options]")
        print("\nExamples:")
        print("  python test.py examples/math_utils.py fibonacci")
        print("  python test.py examples/math_utils.py fibonacci --verbose")
        print("  python test.py examples/string_utils.py capitalize_words --no-run")
        sys.exit(1)
    
    main()