from typing import Union
import math

data = [2,4,4,4,5,5,7,9]


def avg(values:list) -> Union[float, int]:
    return sum(values) / len(values)


def get_devations(values:list, values_avg:Union[float,int]) -> list:
    """ (v - avg)**2 for v in set of values """
    func = lambda val: (val - values_avg)**2
    deviations = list(map(func, values))
    return deviations

def get_standard_deviation(values:list, population:bool) -> int:
    """ Calculates Population or Sample of values """
    if population:
        """https://en.wikipedia.org/wiki/Standard_deviation"""

        return math.sqrt(avg(get_devations(values, avg(values))))
    else:
        # Is sample
        sample_n = len(values)-1 # Div by n-1
        return math.sqrt(sum(get_devations(values, avg(values))) / sample_n)



# https://www.datacamp.com/tutorial/covariance
# Really good for covaraice
def get_covariance(x:list, y:list)->Union[float,int]:
    """   """
    x_avg, y_avg = avg(x), avg(y)

    n:int = len(x)

    x_deviations = list(map(lambda x: x-x_avg, x))
    y_deviations = list(map(lambda y: y-y_avg, y) )

    # len of x & y must be same
    # get prod of each corresponding x & y devation 
    multiplied_corr_pairs = \
        list(map(lambda xyd: float(xyd[0]*xyd[1]), [[x_deviations[index],y_deviations[index]] for index in range(len(x_deviations)) ]))
    
    sum_of_products = sum(multiplied_corr_pairs)

    cov:float = sum_of_products/(n-1)
    return cov


x=[2,4,6,8,9]
y=[5,9,13,21,34]

x = [89,43,36,36,95,10,66,34,38,20,26,29,48,64,6,5,36,66,72,40]
y = [21,46,3,35,67,95,53,72,58,10,26,34,90,33,38,20,56,2,47,15]


if __name__ == "__main__":
    print(f"cov: {get_covariance(x,y)}")
    print(f"std x: {get_standard_deviation(x)}")