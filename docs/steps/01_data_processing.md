# Data processing

Raw data is retrieved from https://www.manythings.org/anki/, and stored in the raw data folder defined by `

Here is an sample of data structure:

```
# English text | Translated text | Author

Hi.	Ciao!	CC-BY 2.0 (France) Attribution: tatoeba.org #538123 (CM) & #607364 (Cero)
Hi.	Ciao.	CC-BY 2.0 (France) Attribution: tatoeba.org #538123 (CM) & #4522287 (Guybrush88)
Run!	Corri!	CC-BY 2.0 (France) Attribution: tatoeba.org #906328 (papabear) & #906347 (Guybrush88)
Run!	Corra!	CC-BY 2.0 (France) Attribution: tatoeba.org #906328 (papabear) & #906348 (Guybrush88)
```

To process the data we run:

```sh
python scripts/process_raw_data.py ita.txt

# Output:
#    Hi,Ciao
#    Run,Corri
#    Run,Corra
```

