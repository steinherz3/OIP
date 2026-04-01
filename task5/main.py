from search_system import SearchSystem

if __name__ == '__main__':
    search_system = SearchSystem()

    request = "Экспорт нефти под санкциями и заявления МИДа"
    results = search_system.find(request)

    print("Найденные URL:")
    for url in results:
        print(url)
