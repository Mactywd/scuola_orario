# Parsing orario da CSV a JSON

L'uso è abbastanza semplice: su google sheets (o microsoft excel) selezionare il foglio e esportare come CSV.

Poi mettere il CSV in questa cartella con il nome "orario.csv"

In caso nel file excel ci siano caselle unite o comunque qualche tipo di ambiguità, cambiare il valore di `HANDLE_UNPARSED_DATA`.

Infine runnare il file con `python main.py`