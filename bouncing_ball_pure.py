import time

# Physics Constants
GRAVITY = 9.80665    # m/s^2
RESTITUTION = 0.7    # Energy retention (0.0 to 1.0)
TIME_STEP = 0.05     # seconds
STOP_THRESHOLD = 0.1 # Velocity below which the ball stops

def simulate_bounce(h0=10.0, v0=0.0):
    """
    Simulates a ball falling and bouncing until it loses energy.
    Returns a list of (time, height, velocity) tuples.
    """
    h = h0
    v = v0
    t = 0.0
    
    results = [(t, h, v)]
    
    print(f"{'Time (s)':<10} | {'Height (m)':<10} | {'Velocity (m/s)':<15}")
    print("-" * 40)

    while True:
        # Update physics using Euler integration
        v -= GRAVITY * TIME_STEP
        h += v * TIME_STEP
        t += TIME_STEP

        # Collision with the ground
        if h <= 0:
            h = 0
            v = -v * RESTITUTION  # Bounce back with energy loss
            
            # Check if the ball should come to a rest
            if abs(v) < STOP_THRESHOLD:
                v = 0
                results.append((t, h, v))
                break
        
        results.append((t, h, v))
        
        # Log every few steps to avoid terminal flood
        if len(results) % 5 == 0:
             print(f"{t:<10.2f} | {h:<10.2f} | {v:<15.2f}")

    print("-" * 40)
    print(f"Ball settled at t = {t:.2f}s after {len(results)} simulation steps.")
    return results

if __name__ == "__main__":
    simulate_bounce()
