# Data documentation 

## General notes to get all of the scripts/notebooks working 

The data/ folder that lives on my machine has been excluded from the repository to not bloat github. 
  - the connectome files are public downloads. The links and the exact versions I use are in "The connectome files" below.
  - if you have trouble getting any of them, just contact me using the contact email in the readme.

Because paths and file directories can get messy: 
In any file, script, or notebook, import DATA and build paths from it with /. 

```python 
from fly_ctl.paths import DATA # data folder 
# fly_ctl is a "package" so should work from anywhere inside the project.
    
# example usage
meta = pd.read_feather(DATA / "banc" / "banc_888_meta.feather")
```
- Reading: DATA / "folder" / "file" gives the full path, whatever folder you run from.
- Writing: it works the same way; create the folder first if it might not exist.

```python
out = DATA / "recordings"
out.mkdir(exist_ok=True)
np.savez(out / "walk.npz", spikes=spikes)
```

- Repo root: `from fly_ctl.paths import ROOT` if you need something outside data/.
- Never type a path starting with `data/` or an absolute path anywhere else. `fly_ctl/paths.py` is the only file that knows where things live.

### Where the import works

The import works from any folder (repo root, notebooks/, scripts/, anywhere else) as long as Python is running inside this project's environment. Set that up once after cloning:

```bash
uv sync
```

Then either run things with `uv run python <file>`, or pick the repo's `.venv` as the interpreter/kernel in your editor. It will not work with your system Python or another project's environment, because `fly_ctl` is only installed in this one.

### Keeping the data somewhere else

By default `DATA` is the `data/` folder in the repo root. To use a different location (like a bigger disk), set this in your shell before running anything. No code changes needed.

```bash
export FLY_CTL_DATA=/path/to/your/data
```

## What goes in data/

```
data/
  banc/       female fly, brain + nerve cord
  malecns/    male fly, brain + nerve cord
```

Anything else that shows up in data/ is produced by the code in this repo and can be rebuilt.

## The connectome files

These are the exact files I use. All of them are public downloads.

### BANC, version 888

Project page: https://github.com/htem/BANC-project

Download folder: https://storage.googleapis.com/lee-lab_brain-and-nerve-cord-fly-connectome/compiled_data/banc_888/

| File | What it is | Size | md5 |
|---|---|---|---|
| `banc_888_meta.feather` | one row per neuron: labels, type, side, chemical | 57,522,234 bytes | `da566940d6bcfb2f495cdfe09494a0d2` |
| `banc_888_edgelist_simple_v3.feather` | one row per connection: from, to, synapse count | 359,161,658 bytes | `08542b0771db7418ed474be60dc9886c` |

Downloaded Dec 31, 2026. The meta file gets edited in place by its authors without a version change (last on Dec 28, 2026), so a later download may have a different md5.

### MaleCNS, version 1.0.1

Project page: https://male-cns.janelia.org/ (release notes: https://male-cns.janelia.org/release/)

Download folder: https://storage.googleapis.com/flyem-male-cns/v1.0.1/connectome-data/flat-connectome/

| File | What it is | Size | md5 |
|---|---|---|---|
| `body-annotations-male-cns-v1.0.1-minconf-0.5.feather` | one row per neuron: labels, type, side, entry nerve | 14,491,242 bytes | `87f24d77b57bdb134c5ed3c9dcd8d2a8` |
| `connectome-weights-male-cns-v1.0.1-minconf-0.5-traced-only.feather` | one row per connection: from, to, synapse count | 621,774,122 bytes | `2e29975f1912c4293ac3944014b70e17` |
| `body-neurotransmitters-male-cns-v1.0.feather` | the predicted chemical for each neuron | 43,282,834 bytes | `3d842b12fe5c49eefade528d7dd24a1f` |

Downloaded Jan 1, 2027 (the first two) and Dec 31, 2026 (the third). There is no 1.0.1 version of the neurotransmitter file, so that one comes from the v1.0 folder: https://storage.googleapis.com/flyem-male-cns/v1.0/connectome-data/flat-connectome/

Version 1.0.1 has the same wiring as 1.0. It updates some labels and splits each connection's synapse count by where it lands on the receiving neuron.

### Getting them

```bash
mkdir -p data/banc data/malecns

banc=https://storage.googleapis.com/lee-lab_brain-and-nerve-cord-fly-connectome/compiled_data/banc_888
curl -o data/banc/banc_888_meta.feather $banc/banc_888_meta.feather
curl -o data/banc/banc_888_edgelist_simple_v3.feather $banc/banc_888_edgelist_simple_v3.feather

male=https://storage.googleapis.com/flyem-male-cns
curl -o data/malecns/body-annotations-male-cns-v1.0.1-minconf-0.5.feather $male/v1.0.1/connectome-data/flat-connectome/body-annotations-male-cns-v1.0.1-minconf-0.5.feather
curl -o data/malecns/connectome-weights-male-cns-v1.0.1-minconf-0.5-traced-only.feather $male/v1.0.1/connectome-data/flat-connectome/connectome-weights-male-cns-v1.0.1-minconf-0.5-traced-only.feather
curl -o data/malecns/body-neurotransmitters-male-cns-v1.0.feather $male/v1.0/connectome-data/flat-connectome/body-neurotransmitters-male-cns-v1.0.feather
```

About 1.1 GB in total. To check you have the same files I do, run `md5sum data/banc/* data/malecns/*` and compare with the tables above.
