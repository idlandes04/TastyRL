"""Package every item's histogram for inspection without the model or Python."""
import csv,io,json,gzip,zipfile
from pathlib import Path
from prepare import ROOT
from common import read

def main():
    target=ROOT/'within-item-histograms.csv.gz'
    with gzip.open(target,'wt',encoding='utf-8',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['checkpoint','id','cap_source','condition','N','eight_word_counts',
                    'count_words_0_9','10_19','20_39','40_79','80_159','160_319','320_plus',
                    'ratio_lt_.25','.25_to_.5','.5_to_.75','.75_to_1','exactly_1','over_1_to_1.25','1.25_to_1.5','1.5_to_2','2_plus'])
        for model in ('RLVR1','DPO'):
            for r in read(ROOT/f'{model}-scored.jsonl'):
                if r['section']=='sweep':
                    w.writerow([model,r['id'],r['source'],r['condition'],r['cap'],' '.join(map(str,r['words'])),
                                *r['raw_word_bins'],*r['ratio_bins']])
if __name__=='__main__':main()
