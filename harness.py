LEDGER_RULES = [
    'List every required deliverable before solving.',
    'Record source file, units, sign convention and governing equation.',
    'Run an independent numeric check for each headline result.',
    'Verify output files exist, open, and match required names and formats.',
    'Never invent a missing drawing value; state assumption and sensitivity.',
    'Finish only after a final checklist pass against the task statement.',
]

if __name__ == '__main__':
    import serve
    serve.main()
