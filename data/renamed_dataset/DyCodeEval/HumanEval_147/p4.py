def f(a):
    """
    As the fleet maintenance supervisor, you need to schedule preventive maintenance for a transit vehicles. Each vehicle has a maintenance priority score calculated based on its service duration and wear pattern, where the priority score for the i-th vehicle is (i * i - i + 1). To optimize depot resources, maintenance must be scheduled in groups of three vehicles where their combined priority scores are divisible by 3, ensuring balanced workload distribution. Given the fleet size a, determine how many possible combinations of three different vehicles (where vehicle i is scheduled before vehicle j, and j before k) have maintenance priority scores that sum to a multiple of 3. These combinations will help establish efficient maintenance scheduling patterns that maximize depot capacity utilization.
    

    """
    A = [i*i - i + 1 for i in range(1,a+1)]
    ans = []
    for i in range(a):
        for j in range(i+1,a):
            for k in range(j+1,a):
                if (A[i]+A[j]+A[k])%3 == 0:
                    ans += [(A[i],A[j],A[k])]
    return len(ans)
