# Intro to NLP

In this repo we will have a look at various topics related to NLP.

### The way to success:

Please work in pairs through all the notebooks in this particular order:

1. [Spam Classifier](1_Spam_Classifier.ipynb)
2. [Zero Shot Learning](1_Spam_Zero_Shot.ipynb)


In the first notebook you will do basic text processing and train a model to classify spam.
In the second notebook you will use a pretrained network from the Transformers library and do Zero Shot Learning to predict spam.

## Testing

Some of the notebooks, the ones with exercises for you also have tests. These tests work as long as you use the signature we provided. 
How to run the tests:
```bash
pytest # this will run all the tests
pytest test/test_1_Notebook_template.py # this runs only tests for first notebook
```

In case you are wondering if your code is right or not, you can use the tests to see if your code returns the correct outputs.


## Environment
Make sure you have the latest version of macOS (currently Monterey) installed.
Also make sure that xcode is installed and updated: 

```BASH
xcode-select --install
```

Then we can go on to install hdf5:

```BASH
 brew install hdf5
```
With the system setup like that, we can go and create our environment and install tensorflow

```BASH
pyenv local 3.9.4
python -m venv .venv
source .venv/bin/activate
export HDF5_DIR=/opt/homebrew/Cellar/hdf5/1.12.1

pip install -U pip
pip install --no-binary=h5py h5py
pip install tensorflow-macos
pip install tensorflow-metal
pip install -r requirements.txt
```
