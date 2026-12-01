import catalog

def run_menu():
    print("\nWelcome to the PC Builder Configurator (Single-File Mode)!\n")
    catalog.print_cpu_table()
    catalog.print_gpu_table()

def main():
    run_menu()

if __name__ == "__main__":
    main()
