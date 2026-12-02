from sys import setrecursionlimit


dosage = 1
halfLife = 5
injectionPeriod = 7
initialLevel = 1
days = 30
if days > 1000:
    setrecursionlimit(days+1000)
else:
    setrecursionlimit(1000)


def halfLifeFormula(t): # N(7)
    return (1/2)**(t/halfLife)
N=halfLifeFormula

def determine(days,currentLevel=initialLevel,inPer=injectionPeriod,logging=0):
    if logging != 0:
        recursiveLogging = logging-1
        print(f"Calculating for an initial level of {currentLevel} over a course of {days}")
    else:
        recursiveLogging = 0
    if days == 0:
        return currentLevel
    elif days <= inPer:
        return currentLevel*halfLifeFormula(days)
    else:
        x = 1 + determine(days-inPer, currentLevel, inPer, recursiveLogging)
        return x*halfLifeFormula(inPer)


# beforeInjectionLevel = determine(days)

originalDosageLevel = determine(40,inPer=5)
print(f"Level before first injection of new schedule: {originalDosageLevel:.4f}")
newLevel = determine(days,1+originalDosageLevel)
print(f"Level before injection after {days} days with new schedule: {newLevel:.4f}")

percentageOfOptimal = newLevel/determine(days,originalDosageLevel, inPer=5)
percentageDeficit = 1 - percentageOfOptimal
requiredIncrease = 1/percentageOfOptimal
print(f"Percentage below optimal: {100*percentageDeficit:.2f}%")
print(f"Require factor increase of dosage: {requiredIncrease:.4f}")

efficiencyLoss = (injectionPeriod/halfLife)/requiredIncrease
print(f"{100*efficiencyLoss:.2f}%")