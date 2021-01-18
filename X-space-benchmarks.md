# X space benchmarks 

Grid:

```
light_kin.extend([dict(x=x, Q2=90) for x in np.geomspace(0.008, 0.99, 10).tolist()])
light_kin.extend([dict(x=0.01, Q2=Q2) for Q2 in np.geomspace(2, 90, 10).tolist()])
```

## ZM-FNS @ NLO

| CC |  uonly |  ToyLHAPDF |  
|----|--------|------------|
| F2total| okay | okay|
| F2light| okay | def not matching |
| FLtotal| okay | okay|
| FLlight| okay | def not matching |
| F3total| okay | okay|
| F3light| okay | def not matching |


| NC |  uonly |  ToyLHAPDF |  
|----|--------|------------|
| F2total| okay | okay|
| F2light| okay | def not matching |
| FLtotal| okay | okay|
| FLlight| okay | def not matching |
| F3total| okay | okay|
| F3light| okay | def not matching |

def not matching: in xspace "light" = u + d + s 

## FFNS @ LO:

| CC | ToyLHAPDF | sbaronly | 
|----|-----------|----------|
| F2total| okay | okay|
| F2light| okay | okay | 
| F2charm| okay | okay | 
| FLcharm| okay | okay | 
| F3total|  **NO** | **NO**|
| F3light| okay | okay|
| F3charm|  **NO**  | **NO** |


| NC | ToyLHAPDF | sbaronly |
|----|-----------|----------|
| F2total| okay | okay|
| F2light| okay | okay | 
| F3total| okay (- sign)| okay (- sign)|
| F3light| okay (- sign)| okay (- sign)|

## FFNS @ NLO:

| CC | ToyLHAPDF | sbaronly | note |
|----|-----------|----------|------|
| F2total| **NO** | **NO** | charm < total |
| F2light| **NO** | **NO** | |
| F2charm| **NO** | **NO** | |
| FLcharm| **NO** | **NO** | |
| F3charm| **NO** | **NO** | |

Difference always proportional to Q^2  

| NC | sbaronly | note |
|----|----------|------|
| F2total| **NO** | |
| F2light| **NO** | |
| FLtotal| **NO** | |
| FLlight| **NO** | |
| F3total| **NO** (- sign)| |
| F3light| **NO** (- sign)| |

Difference always proportional to Q^2  

