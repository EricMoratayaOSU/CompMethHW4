import math
from random import random as rnd
from scipy.integrate import quad
from scipy.optimize import fsolve

def ln_PDF(D, mu, sig):
    if D <= 0.0:
        return 0.0
    p = 1 / (D * sig * math.sqrt(2 * math.pi))
    _exp = -((math.log(D) - mu)**2) / (2 * sig**2)
    return p * math.exp(_exp)

def getFDMaxFDMin(mean_ln, sig_ln, D_Min, D_Max):
    F_DMax, _ = quad(ln_PDF, 0, D_Max, args=(mean_ln, sig_ln))
    F_DMin, _ = quad(ln_PDF, 0, D_Min, args=(mean_ln, sig_ln))
    return F_DMin, F_DMax

def root_func(D_guess, target_P, mean_ln, sig_ln, D_Min, F_DMin, F_DMax):
    current_integral, _ = quad(ln_PDF, D_Min, D_guess[0], args=(mean_ln, sig_ln))
    F_trunc_D = current_integral / (F_DMax - F_DMin)
    return F_trunc_D - target_P

def makeSample(args, N=100):
    mean_ln, sig_ln, D_Min, D_Max, F_DMax, F_DMin = args
    probs = [rnd() for _ in range(N)] 
    d_s = []
    initial_guess = [(D_Min + D_Max) / 2.0]
    
    for p in probs:
        root = fsolve(root_func, initial_guess, args=(p, mean_ln, sig_ln, D_Min, F_DMin, F_DMax))
        d_s.append(root[0])
        
    return d_s

def sampleStats(D, doPrint=False):
    N = len(D)
    mean = sum(D) / N
    var = sum((d - mean)**2 for d in D) / (N - 1)
    if doPrint:
        print(f"mean = {mean:0.3f}, var = {var:0.3f}")
    return mean, var

def getPreSievedParameters(mean_ln, sig_ln):
    st_mean_ln = input(f'Mean of ln(D) for the pre-sieved rocks? (ln({math.exp(mean_ln):0.1f})={mean_ln:0.3f}, where D is in inches):').strip()
    mean_ln = mean_ln if st_mean_ln == '' else float(st_mean_ln)
    st_sig_ln = input(f'Standard deviation of ln(D) for the pre-sieved rocks? ({sig_ln:0.3f}):').strip()
    sig_ln = sig_ln if st_sig_ln == '' else float(st_sig_ln)
    return mean_ln, sig_ln

def getSieveParameters(D_Min, D_Max):
    st_D_Max = input(f'Large aperture size? ({D_Max:0.3f}):').strip()
    D_Max = D_Max if st_D_Max == '' else float(st_D_Max)
    st_D_Min = input(f'Small aperture size? ({D_Min:0.3f}):').strip()
    D_Min = D_Min if st_D_Min == '' else float(st_D_Min)
    return D_Min, D_Max

def getSampleParameters(N_samples, N_sampleSize):
    st_N_Samples = input(f'How many samples? ({N_samples}):').strip()
    N_samples = N_samples if st_N_Samples == '' else int(st_N_Samples)
    st_N_SampleSize = input(f'How many items in each sample? ({N_sampleSize}):').strip()
    N_sampleSize = N_sampleSize if st_N_SampleSize == '' else int(st_N_SampleSize)
    return N_samples, N_sampleSize

def makeSamples(args):
    mean_ln, sig_ln, D_Min, D_Max, F_DMax, F_DMin, N_sampleSize, N_samples, doPrint = args
    Samples, Means = [], []
    for n in range(N_samples):
        sample = makeSample((mean_ln, sig_ln, D_Min, D_Max, F_DMax, F_DMin), N=N_sampleSize)
        Samples.append(sample)
        s_mean, s_var = sampleStats(sample)
        Means.append(s_mean)
        if doPrint:
            print(f"Sample {n+1:2d}: mean = {s_mean:0.3f}, var = {s_var:0.3f}")
    return Samples, Means

def main():
    mean_ln, sig_ln = math.log(2), 1.0
    D_Max, D_Min = 1.0, 3.0 / 8.0
    N_samples, N_sampleSize = 11, 100

    mean_ln, sig_ln = getPreSievedParameters(mean_ln, sig_ln)
    D_Min, D_Max = getSieveParameters(D_Min, D_Max)
    N_samples, N_sampleSize = getSampleParameters(N_samples, N_sampleSize)
    
    F_DMin, F_DMax = getFDMaxFDMin(mean_ln, sig_ln, D_Min, D_Max)

    print("\nGenerating samples (this may take a few moments with fsolve + quad)...")
    Samples, Means = makeSamples((mean_ln, sig_ln, D_Min, D_Max, F_DMax, F_DMin, N_sampleSize, N_samples, True))

    stats_of_Means = sampleStats(Means)
    print(f"\nMean of the sampling mean:  {stats_of_Means[0]:0.3f}")
    print(f"Variance of the sampling mean:  {stats_of_Means[1]:0.6f}")

if __name__ == '__main__':
    main()
    