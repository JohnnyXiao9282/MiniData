import numpy as np


class Sample:
    """One data item: an image (or path to it) with an optional label."""

    def __init__(self, sample_id, path = None, data = None, label = None, metadata = None):
        self.sample_id = sample_id
        self.path = path
        self.data = data
        self.label = label
        self.metadata = metadata if metadata is not None else {}
    
    
    def is_labeled(self):
        return self.label is not None

    def set_label(self, label):
        self.label = label

    def clear_label(self):
        self.lalel = None


class Dataset:
    """A collection of Samples keyed by sample_id."""

    def __init__(self, samples=None):
        # TODO: create a dict keyed by sample_id; add any initial samples
        pass

    def __len__(self):
        # TODO: number of samples
        pass

    def __getitem__(self, sample_id):
        # TODO: return the sample with this id
        pass

    def add(self, sample):
        # TODO: add sample; raise ValueError if the id already exists
        pass

    def remove(self, sample_id):
        # TODO: remove and return the sample; raise KeyError if missing
        pass

    def labeled(self):
        # TODO: return a list of labeled samples
        pass

    def unlabeled(self):
        # TODO: return a list of unlabeled samples
        pass

    def split(self, train, val, test, seed=0):
        # TODO: fractions must sum to 1; shuffle ids with np.random.default_rng(seed);
        # slice into three disjoint groups; return (train_ds, val_ds, test_ds)
        pass
