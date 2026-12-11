// Service Worker - Tiếng Trung Công Xưởng (PWA Offline First)
const CACHE_NAME = "tieng-trung-xuong-v4";

const STATIC_ASSETS = [
  "./",
  "./index.html",
  "./styles.css",
  "./app.js",
  "./manifest.json",
  "./data/factory_data.js",
  "./data/sentences.json",
  "./assets/icon-192.png",
  "./assets/icon-512.png",
  "./assets/apple-touch-icon.png",
  "./assets/favicon.png"
];

// 1. Cài đặt Service Worker và nạp trước tài nguyên cốt lõi vào bộ nhớ đệm
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      console.log("[PWA Service Worker] Đang lưu bộ nhớ đệm tài nguyên tĩnh...");
      return cache.addAll(STATIC_ASSETS);
    }).then(() => self.skipWaiting())
  );
});

// 2. Kích hoạt và dọn dẹp các phiên bản cache cũ
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((name) => {
          if (name !== CACHE_NAME) {
            console.log("[PWA Service Worker] Xóa cache cũ:", name);
            return caches.delete(name);
          }
        })
      );
    }).then(() => self.clients.claim())
  );
});

// 3. Xử lý yêu cầu mạng: Ưu tiên Cache để mở siêu tốc và dùng Offline trong nhà xưởng
self.addEventListener("fetch", (event) => {
  const request = event.request;

  // Bỏ qua các yêu cầu không phải GET hoặc chrome-extension
  if (request.method !== "GET" || !request.url.startsWith("http")) {
    return;
  }

  event.respondWith(
    caches.match(request).then((cachedResponse) => {
      if (cachedResponse) {
        // Tài nguyên có trong cache -> Trả về ngay, đồng thời cập nhật ngầm nếu có mạng
        fetch(request).then((networkResponse) => {
          if (networkResponse && networkResponse.status === 200) {
            caches.open(CACHE_NAME).then((cache) => {
              cache.put(request, networkResponse.clone());
            });
          }
        }).catch(() => {
          // Đang offline -> Bỏ qua lỗi mạng
        });
        return cachedResponse;
      }

      // Chưa có trong cache -> Thử tải từ mạng và tự động lưu vào cache
      return fetch(request).then((networkResponse) => {
        if (!networkResponse || networkResponse.status !== 200 || networkResponse.type === "opaque") {
          return networkResponse;
        }

        const responseToCache = networkResponse.clone();
        caches.open(CACHE_NAME).then((cache) => {
          cache.put(request, responseToCache);
        });

        return networkResponse;
      }).catch(() => {
        // Khi mất mạng và là trang HTML điều hướng, trả về index.html từ cache
        if (request.mode === "navigate") {
          return caches.match("./index.html");
        }
      });
    })
  );
});
