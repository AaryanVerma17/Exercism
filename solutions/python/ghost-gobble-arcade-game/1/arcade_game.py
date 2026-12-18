"""Functions for implementing the rules of the classic arcade game Pac-Man."""
power_pellet_active = True
touching_ghost = True
touching_dot = True
touching_power_pallet = True
has_eaten_all_dots = True
def eat_ghost(power_pellet_active, touching_ghost):
    if power_pellet_active == True and touching_ghost == True:
        return True
    else :
        return False


def score(touching_power_pellet, touching_dot):
    if touching_power_pellet == True or touching_dot == True:
        return True
    else : 
        return False


def lose(power_pellet_active, touching_ghost):
    if touching_ghost == True and not power_pellet_active == True:
        return True
    else :
        return False


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    if has_eaten_all_dots == True and not lose(power_pellet_active , touching_ghost):
        return True
    else: 
        return False
