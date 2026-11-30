import os
import random
import string
import traceback
import tempfile
import inspect
from pathlib import Path

from parser import (
    checkIfWeirdYAML, keyMiner, getKeyRecursively,
    getValuesRecursively, getValsFromKey, checkIfValidHelm,
    readYAMLAsStr, checkParseError, loadMultiYAML, checkIfValidK8SYaml
                   )

## Helper Functions

def random_string(length = 10):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))


def random_path():
    return random.choice(['', '.github/workflows/', 'helm/values/', 'charts/values/', '']) + random_string() + '.yaml'


def random_value():
    return random.choice([None, True, False, random.randint(-100, 100), '', random_string(), 'name'])


def random_dict():
    return {'name': random_value(), random_string(): random_value(),
            'nested': {'name': random_value()},
            'items': [{'name': random_value()}, random_value()]}


def random_yaml():
    contents = [
        f'apiVersion: v1\nkind: Pod\nmetadata:\n  name: {random_string()}\n',
        f'name: {random_string()}\nvalue: {random.randint(-100, 100)}\n',
        'name: [unclosed\n', '', '[]\n', 'null\n',
        '1.5: value\n',
        '1: first\n---\n1: second\n',
        'apiVersion: v1\nkind: Pod\n---\n[]\n',
        'name: first\n---\nname: second\n'
               ]
    return random.choice(contents)


def ensure_crash_dir():
    os.makedirs('crashes', exist_ok=True)


def log_crash(func_name, inp, error):
    ensure_crash_dir()
    filename = f'crashes/{func_name}_crash.txt'
    with open(filename, 'a', encoding='utf-8') as f:
        f.write('---- CRASH ----\n')
        f.write(f'Function: {func_name}\nInput: {inp!r}\nError:\n{error}\n\n')
    print(f'[!] Exception in {func_name}')


## Fuzzing Functions

def run_case(func, args, inp=None):
    try:
        result = func(*args)
        # Generator functions must be consumed to execute their bodies.
        if inspect.isgenerator(result):
            list(result)
    except Exception:
        log_crash(func.__name__, args if inp is None else inp, traceback.format_exc())
        return 1
    return 0


def fuzz_onearg(func, gen, iterations = 30):
    print(f'[+] Fuzzing {func.__name__} (1 arg)')
    return sum(run_case(func, (gen(),)) for _ in range(iterations))


def fuzz_twoarg(func, gen1, gen2, iterations = 30):
    print(f'[+] Fuzzing {func.__name__} (2 args)')
    return sum(run_case(func, (gen1(), gen2())) for _ in range(iterations))


def fuzz_threearg(func, gen1, gen2, gen3, iterations = 30):
    print(f'[+] Fuzzing {func.__name__} (3 args)')
    return sum(run_case(func, (gen1(), gen2(), gen3())) for _ in range(iterations))


def fuzz_yaml(func, iterations = 30):
    print(f'[+] Fuzzing {func.__name__} (YAML file)')
    crashes = 0
    with tempfile.TemporaryDirectory() as folder:
        for i in range(iterations):
            content = random_yaml()
            path = Path(folder) / f'test_{i}.yaml'
            path.write_text(content, encoding='utf-8')
            crashes += run_case(func, (str(path),), content)
    return crashes


## Main

def main():
    random.seed(42)
    print('=== Slikube Project Fuzzer ===')
    crashes = 0
    crashes += fuzz_onearg(checkIfWeirdYAML, random_path)
    crashes += fuzz_twoarg(keyMiner, random_dict, random_value)
    crashes += fuzz_twoarg(getKeyRecursively, random_dict, list)
    crashes += fuzz_onearg(getValuesRecursively, random_dict)
    crashes += fuzz_threearg(getValsFromKey, random_dict, lambda: random.choice(['name', 'nested', random_string()]), list)
    crashes += fuzz_onearg(checkIfValidHelm, random_path)
    crashes += fuzz_yaml(readYAMLAsStr)
    crashes += fuzz_yaml(checkParseError)
    crashes += fuzz_yaml(loadMultiYAML)
    crashes += fuzz_yaml(checkIfValidK8SYaml)
    print(f'\nFuzzing completed. 300 executions; {crashes} exceptions.')
    print('Check crashes/ for crash logs if exceptions were found.')


if __name__ == '__main__':
    main()
