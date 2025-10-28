from Cov_and_std import get_covariance, get_standard_deviation

x = [61, 62, 73, 74, 82, 86]
y = [157, 168, 170, 181, 191, 185]

def pearson_correlation(x:list, y:list) -> float:
    """ Sensitve to outliers  """
    return get_covariance(x, y) / (get_standard_deviation(x, False)*get_standard_deviation(y, False))


def spearman_correlation(x:list, y:list) -> float:
    """ 
    Good for datasets where outliers are present
    
    Similar formular to pearson except x,y values are swapped out by their ranks
        the rank of each elem in each arr is simply smallest to largest
        x = [61, 73, 45] = [2, 3, 1]  
        Helpful Tutorial: https://www.youtube.com/watch?v=9dr8rJ9fE7o&t=350s
        """
    
    def _get_ranks(es:list)->list:
        """ Gets ranks and avg's ties - ranks are NOT in index range (0)"""
        elems_and_occurances = {}

        for e in es:
            if e not in elems_and_occurances:
                elems_and_occurances.update({e: 1})
            else:
                elems_and_occurances[e] += 1

        dups_and_avgs = {}
       
        es_sorted = es.copy()
        es_sorted.sort()

        e_ranks = []
        for e in es:
            occurances = elems_and_occurances[e]
            if occurances > 1:
                if e not in dups_and_avgs:
                    # Store average of ties for this element (for use with other same occurances)
                    indexes = [index+1 for index, elem in enumerate(es_sorted) if e == elem] # Find indexes in es of this occurance
                    avg:float = sum(indexes) / len(indexes)
                    dups_and_avgs.update({e: avg})
                
                e_ranks.append(dups_and_avgs[e])
                 
            else:
                e_ranks.append(es_sorted.index(e)+1)
        
        return e_ranks

    x_rank:list = _get_ranks(x)
    y_rank:list = _get_ranks(y) 

    return pearson_correlation(x_rank, y_rank)


if __name__ == "__main__":
    print(f"Pearson Correlation (LINEAR R): {pearson_correlation(x,y)}")
    print(f"Spearman Correlation (MONOTOINC R): {spearman_correlation(x,y)}")