#include <algorithm>
#include <atomic>
#include <chrono>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <numeric>
#include <random>
#include <string>
#include <thread>
#include <vector>

using namespace std::chrono;

// --- 1. Эмуляция целевой системы (Target System) ---
// Имитируем обращение к БД или вызов внешнего API
bool simulate_network_request() {
    // Генерируем случайную задержку от 10 до 50 мс
    thread_local std::mt19937 generator(std::random_device{}());
    std::uniform_int_distribution<int> distribution(10, 50);

    int delay = distribution(generator);
    std::this_thread::sleep_for(milliseconds(delay));

    // Имитируем ~5-7% вероятность ошибки (HTTP 500)
    return distribution(generator) > 12;
}

// --- 2. Глобальные счетчики метрик ---
std::atomic<int> successful_requests(0);
std::atomic<int> failed_requests(0);
std::mutex latencies_mutex;
std::vector<double> latencies;  // Хранение времени отклика каждого запроса

// --- 3. Логика виртуального пользователя (Worker) ---
void load_worker(int requests_per_thread) {
    std::vector<double> local_latencies;
    local_latencies.reserve(requests_per_thread);

    for (int i = 0; i < requests_per_thread; ++i) {
        auto start_time = high_resolution_clock::now();

        bool success = simulate_network_request();

        auto end_time = high_resolution_clock::now();
        duration<double, std::milli> elapsed = end_time - start_time;

        local_latencies.push_back(elapsed.count());

        if (success) {
            successful_requests++;
        } else {
            failed_requests++;
        }
    }

    // Добавляем локальные метрики в глобальный вектор
    std::lock_guard<std::mutex> lock(latencies_mutex);
    latencies.insert(latencies.end(), local_latencies.begin(), local_latencies.end());
}

// --- 4. Запуск отдельного нагрузочного сценария ---
void run_load_scenario(const std::string& scenario_name,
                       int num_threads,
                       int requests_per_thread,
                       int ramp_up_ms) {
    // Сброс метрик перед запуском сценария
    successful_requests.store(0);
    failed_requests.store(0);
    latencies.clear();

    const int total_requests = num_threads * requests_per_thread;
    latencies.reserve(total_requests);

    std::cout << "==========================================================\n";
    std::cout << "Scenario: " << scenario_name << "\n";
    std::cout << "Virtual Users (Threads): " << num_threads << "\n";
    std::cout << "Requests per User:       " << requests_per_thread << "\n";
    std::cout << "Total Requests planned:  " << total_requests << "\n";
    std::cout << "Ramp-up step:            " << ramp_up_ms << " ms\n";
    std::cout << "----------------------------------------------------------\n";

    auto test_start = high_resolution_clock::now();

    // Запуск потоков генерации нагрузки
    std::vector<std::thread> threads;
    threads.reserve(num_threads);
    for (int i = 0; i < num_threads; ++i) {
        threads.emplace_back(load_worker, requests_per_thread);
        if (ramp_up_ms > 0) {
            std::this_thread::sleep_for(milliseconds(ramp_up_ms));
        }
    }

    // Ожидание завершения всех потоков
    for (auto& t : threads) {
        t.join();
    }

    auto test_end = high_resolution_clock::now();
    duration<double> test_duration = test_end - test_start;

    // --- 5. Анализ и вывод результатов (включая P95 и P99) ---
    std::sort(latencies.begin(), latencies.end());

    double min_latency = latencies.front();
    double max_latency = latencies.back();
    double avg_latency =
        std::accumulate(latencies.begin(), latencies.end(), 0.0) / latencies.size();

    size_t index95 = static_cast<size_t>(latencies.size() * 0.95);
    size_t index99 = static_cast<size_t>(latencies.size() * 0.99);
    if (index95 >= latencies.size()) index95 = latencies.size() - 1;
    if (index99 >= latencies.size()) index99 = latencies.size() - 1;

    double p95 = latencies[index95];
    double p99 = latencies[index99];
    double tps = successful_requests.load() / test_duration.count();
    double error_rate = (100.0 * failed_requests.load()) / total_requests;

    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Execution Time:      " << test_duration.count() << " sec\n";
    std::cout << "Successful Requests: " << successful_requests.load() << "\n";
    std::cout << "Failed Requests:     " << failed_requests.load()
              << " (" << error_rate << "%)\n";
    std::cout << "Throughput (TPS):    " << tps << " req/sec\n";
    std::cout << "Min Latency:         " << min_latency << " ms\n";
    std::cout << "Average Latency:     " << avg_latency << " ms\n";
    std::cout << "P95 Latency:         " << p95 << " ms\n";
    std::cout << "P99 Latency:         " << p99 << " ms\n";
    std::cout << "Max Latency:         " << max_latency << " ms\n\n";
}

// --- 6. Координатор нагрузочного тестирования ---
int main() {
#ifdef NDEBUG
    std::cout << "Build Configuration: RELEASE (C++14)\n\n";
#else
    std::cout << "Build Configuration: DEBUG (C++14)\n\n";
#endif

    // Сценарий 1: Базовый тест (50 потоков, мгновенный старт)
    run_load_scenario("Baseline (50 threads, instant start)", 50, 20, 0);

    // Сценарий 2: Масштабируемость (500 потоков, мгновенный старт)
    run_load_scenario("Scalability (500 threads, instant start)", 500, 20, 0);

    // Сценарий 3: Ступенчатое увеличение нагрузки (50 потоков, Ramp-up 100 мс)
    run_load_scenario("Ramp-up (50 threads, 100 ms step)", 50, 20, 100);

    return 0;
}
