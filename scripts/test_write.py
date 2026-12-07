import os
import glob
import re
import json
import hashlib

os.makedirs("scripts", exist_ok=True)
print("Creating upgrade script via write_file...")
