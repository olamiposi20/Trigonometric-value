import math

def calculate_trig_functions():
    """
    Program to calculate sin, cos, and tan values using math module
    """
    
    print("Trigonometric Function Calculator")
    print("=" * 40)
    
    while True:
        try:
            # Get input from user
            angle_input = input("\nEnter angle in degrees (or 'quit' to exit): ")
            
            if angle_input.lower() == 'quit':
                print("Goodbye!")
                break
            
            # Convert to float
            angle_degrees = float(angle_input)
            
            # Convert degrees to radians (math functions use radians)
            angle_radians = math.radians(angle_degrees)
            
            # Calculate trigonometric functions
            sin_value = math.sin(angle_radians)
            cos_value = math.cos(angle_radians)
            tan_value = math.tan(angle_radians)
            
            # Display results
            print(f"\nResults for {angle_degrees}°:")
            print(f"sin({angle_degrees}°) = {sin_value:.6f}")
            print(f"cos({angle_degrees}°) = {cos_value:.6f}")
            print(f"tan({angle_degrees}°) = {tan_value:.6f}")
            
            # Additional information
            print(f"\nAngle in radians: {angle_radians:.6f}")
            
        except ValueError:
            print("Please enter a valid number!")
        except Exception as e:
            print(f"An error occurred: {e}")

# Alternative function for predefined angles
def common_angles_example():
    """
    Example with common angles
    """
    print("\nCommon Angles Example:")
    print("=" * 30)
    
    common_angles = [0, 30, 45, 60, 90, 180, 270, 360]
    
    for angle in common_angles:
        radians = math.radians(angle)
        sin_val = math.sin(radians)
        cos_val = math.cos(radians)
        tan_val = math.tan(radians)
        
        print(f"\n{angle}°:")
        print(f"  sin: {sin_val:.6f}")
        print(f"  cos: {cos_val:.6f}")
        print(f"  tan: {tan_val:.6f}")

# Function to demonstrate inverse trigonometric functions
def inverse_trig_example():
    """
    Example of inverse trigonometric functions
    """
    print("\nInverse Trigonometric Functions:")
    print("=" * 35)
    
    values = [0, 0.5, 1, -0.5, -1]
    
    for val in values:
        asin_deg = math.degrees(math.asin(val))
        acos_deg = math.degrees(math.acos(val))
        atan_deg = math.degrees(math.atan(val))
        
        print(f"\nFor value {val}:")
        print(f"  arcsin: {asin_deg:.2f}°")
        print(f"  arccos: {acos_deg:.2f}°")
        print(f"  arctan: {atan_deg:.2f}°")

if __name__ == "__main__":
    # Run the main calculator
    calculate_trig_functions()
    
    # Show examples
    common_angles_example()
    
    # Show inverse functions example
    inverse_trig_example()