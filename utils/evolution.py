
def evolutionValue (previous, current):

    absolute_evolution = current - previous
    relative_evolution = absolute_evolution*100/previous if previous != 0 else None

    return {
        'diff_absolute' : absolute_evolution,
        'diff_relative' : relative_evolution
    }