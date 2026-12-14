# 1. Proje Genel Bakışı

## 1.1 Projenin Amacı

Bu proje, Python kullanılarak sıfırdan geliştirilen modüler ve genişletilebilir bir AI Agent Framework oluşturmayı amaçlamaktadır.

Projenin temel amacı yalnızca çalışan bir yapay zekâ agent sistemi geliştirmek değildir. Asıl hedef; modern AI uygulamalarının arkasındaki mimariyi, yazılım tasarım prensiplerini ve bileşenler arası etkileşimleri derinlemesine anlamak ve bu bilgiyi gerçek bir proje üzerinde uygulamaktır.

Günümüzde birçok AI Agent Framework'ü (LangGraph, CrewAI, AutoGen vb.) geliştiricilere hızlı çözümler sunmaktadır. Ancak bu framework'ler çoğu zaman sistemin arka planda nasıl çalıştığını soyutladığı için öğrenme sürecini sınırlandırabilmektedir.

Bu nedenle bu proje kapsamında, mümkün olduğunca hazır mimarilerden bağımsız hareket edilerek sistemin temel bileşenleri sıfırdan geliştirilecektir. Böylece her sınıfın, her katmanın ve her mimari kararın neden var olduğu anlaşılır hale gelecektir.

Bu proje yalnızca bir uygulama geliştirme süreci değil; aynı zamanda yazılım mimarisi, AI sistem tasarımı ve profesyonel yazılım geliştirme süreçlerini öğrenmeye yönelik uzun vadeli bir mühendislik çalışmasıdır.

---

## 1.2 Projenin Vizyonu

Projenin nihai hedefi; yeni özelliklerin mevcut mimariyi bozmadan eklenebildiği, modüler, okunabilir ve sürdürülebilir bir AI Agent Framework oluşturmaktır.

Framework tamamlandığında aşağıdaki yetenekleri destekleyebilecek bir mimariye sahip olması hedeflenmektedir:

- Kullanıcının isteğini analiz edebilme
- Doğru Tool'u seçebilme
- Tool'ları güvenli ve kontrollü şekilde çalıştırabilme
- Gerektiğinde LLM kullanarak karar verebilme
- Farklı veri kaynaklarından bilgi toplayabilme
- Kısa ve uzun dönem hafıza yapılarıyla çalışabilme
- Yeni Tool'ların minimum kod değişikliği ile sisteme eklenebilmesi
- Yeni servislerin mevcut mimariyi bozmadan entegre edilebilmesi

Framework başlangıçta sade tutulacak, ancak ilerleyen aşamalarda aşağıdaki gelişmiş özellikleri destekleyebilecek şekilde tasarlanacaktır:

- Retrieval-Augmented Generation (RAG)
- Web Search
- Planning
- Reflection
- Multi-Step Reasoning
- Long-Term Memory
- Multi-Agent Architecture
- MCP benzeri Tool Protocol yapıları

Bu özelliklerin tamamı başlangıç aşamasında geliştirilmeyecek, ancak mimari tasarlanırken gelecekte eklenebilmeleri göz önünde bulundurulacaktır.

---

## 1.3 Projenin Kapsamı

Bu proje yalnızca çalışan kod üretmeyi hedeflemez.

Asıl amaç; sürdürülebilir, anlaşılabilir ve profesyonel standartlara uygun bir yazılım mimarisi geliştirmektir.

Bu kapsamda proje boyunca;

- Modern yazılım mimarisi prensipleri uygulanacaktır.
- Katmanlı mimari (Layered Architecture) benimsenecektir.
- Modüler yapı korunacaktır.
- Bileşenler arasındaki bağımlılıklar minimum seviyede tutulacaktır.
- Her sınıf yalnızca kendi sorumluluğunu yerine getirecektir.
- Yeni özelliklerin sisteme minimum değişiklik ile eklenebilmesi hedeflenecektir.
- Kod okunabilirliği, gereksiz optimizasyonlardan daha öncelikli olacaktır.

---

## 1.4 Hedef Kitle

Bu proje öncelikli olarak geliştiricisinin öğrenme sürecini desteklemek amacıyla oluşturulmaktadır.

Bununla birlikte proje; daha önce sistemi hiç görmemiş bir yazılım geliştiricisinin veya yapay zekâ destekli bir kod üretim aracının yalnızca bu dokümanı okuyarak sistemi anlayabileceği seviyede dokümante edilecektir.

Bu nedenle alınan her mimari karar yalnızca "ne yapıldığı" ile değil, "neden yapıldığı" ile birlikte kayıt altına alınacaktır.

---

## 1.5 Bu Dokümanın Amacı

Bu doküman, projenin mimari yapısını tanımlayan ve geliştirme süreci boyunca başvurulacak ana referans kaynağıdır.

Kod yazımına başlanmadan önce alınan tüm önemli mimari kararlar öncelikle bu dokümanda tanımlanacaktır.

Dokümanın temel amaçları şunlardır:

- Projenin genel mimarisini tanımlamak
- Her bileşenin sorumluluklarını belirlemek
- Katmanlar arasındaki bağımlılık kurallarını açıklamak
- Alınan tasarım kararlarını gerekçeleriyle birlikte kayıt altına almak
- Geliştirme sürecinin standartlarını belirlemek
- Projenin gelecekte sürdürülebilirliğini sağlamak

Bu doküman, proje boyunca mimari açıdan "tek doğruluk kaynağı" (Single Source of Truth) olarak kabul edilecektir.

# 2. Proje Hedefleri

Bu projenin amacı yalnızca çalışan bir AI Agent sistemi geliştirmek değildir. Asıl hedef, profesyonel yazılım geliştirme süreçlerini takip ederek sürdürülebilir, genişletilebilir ve anlaşılabilir bir yazılım mimarisi oluşturmaktır.

Aşağıdaki maddeler proje boyunca alınacak teknik kararların temelini oluşturacaktır.

---

## 2.1 Birincil Hedefler

### 2.1.1 AI Agent Mimarisini Temelden Öğrenmek

Projede mümkün olduğunca hazır Agent Framework'lerinden bağımsız hareket edilecektir.

Amaç; karar verme mekanizması, Tool yönetimi, bellek yapıları, servis katmanları ve bileşenler arası iletişimin nasıl çalıştığını doğrudan deneyimlemektir.

---

### 2.1.2 Üretim Kalitesine Yakın Bir Yazılım Mimarisi Oluşturmak

Kod yalnızca çalışması için değil; okunabilir, sürdürülebilir ve geliştirilebilir olması amacıyla yazılacaktır.

Her mimari karar uzun vadeli bakım kolaylığı göz önünde bulundurularak alınacaktır.

---

### 2.1.3 Modüler Bir Sistem Tasarlamak

Her bileşen yalnızca kendi sorumluluğunu yerine getirecektir.

Yeni özellikler eklenirken mevcut dosyaların mümkün olduğunca değiştirilmemesi hedeflenecektir.

---

### 2.1.4 Genişletilebilirlik

Framework gelecekte aşağıdaki özelliklerin eklenmesine uygun şekilde tasarlanacaktır:

- Yeni Tool'lar
- Yeni Service'ler
- Yeni Memory türleri
- Yeni LLM sağlayıcıları
- Planning mekanizmaları
- Reflection süreçleri
- Multi-Agent yapıları

Bu özellikler mevcut mimariyi bozmadan sisteme eklenebilmelidir.

---

### 2.1.5 Dokümantasyonun Kod Kadar Değerli Olması

Proje boyunca alınan önemli mimari kararlar yalnızca kod içerisinde bırakılmayacaktır.

Her karar gerekçesiyle birlikte bu dokümanda kayıt altına alınacaktır.

Bu sayede proje uzun süre ara verilse bile geliştirme süreci kaldığı yerden devam ettirilebilir.

---

## 2.2 İkincil Hedefler

Proje aşağıdaki alanlarda da geliştiricisine deneyim kazandırmayı amaçlamaktadır.

- Katmanlı yazılım mimarisi
- SOLID prensipleri
- Dependency yönetimi
- Yazılım dokümantasyonu
- Kod organizasyonu
- Test edilebilir yazılım geliştirme
- Büyük ölçekli proje planlaması
- AI sistem tasarımı

---

## 2.3 Başarı Kriterleri

Bu proje aşağıdaki kriterler sağlandığında hedeflerine ulaşmış kabul edilecektir.

- Yeni Tool eklemek mevcut mimariyi değiştirmeyi gerektirmemelidir.
- Her sınıf yalnızca tek bir sorumluluğa sahip olmalıdır.
- Katmanlar arası bağımlılıklar belirlenen kuralların dışına çıkmamalıdır.
- Kod okunabilirliği korunmalıdır.
- Mimari kararların tamamı dokümante edilmiş olmalıdır.
- Sisteme yeni özellik eklemek mevcut yapıyı bozmayacak kadar kolay olmalıdır.
- Proje yalnızca çalışan değil, sürdürülebilir bir yapıya sahip olmalıdır.

# 3. Projenin Kapsamı Dışındaki Konular (Non-Goals)

Bu bölüm, projenin bilinçli olarak çözmeyi hedeflemediği konuları tanımlar.

Burada belirtilen maddeler, projenin eksik olduğu anlamına gelmez. Aksine, geliştirme sürecinin odak noktasını koruyabilmek amacıyla bilinçli olarak kapsam dışında bırakılmıştır.

İlerleyen aşamalarda bu maddeler yeniden değerlendirilebilir. Ancak proje başlangıcında aşağıdaki konular hedeflenmeyecektir.

---

## 3.1 Framework Bağımlılığı

Projenin ilk sürümünde herhangi bir Agent Framework kullanılmayacaktır.

Özellikle aşağıdaki framework'ler mimariyi oluşturma sürecinde kullanılmayacaktır:

- LangGraph
- CrewAI
- AutoGen
- Haystack Agent
- Benzeri Agent Framework'leri

Amaç, bu yapıların arkasındaki mimariyi sıfırdan geliştirmek ve tam olarak anlamaktır.

---

## 3.2 Performans Optimizasyonu

İlk aşamada performans birincil öncelik değildir.

Öncelik sırası aşağıdaki gibidir:

1. Doğru mimari
2. Kod okunabilirliği
3. Genişletilebilirlik
4. Performans optimizasyonu

Performans iyileştirmeleri, mimari oturduktan sonra değerlendirilecektir.

---

## 3.3 Erken Optimizasyon

Henüz ihtiyaç duyulmayan soyutlamalar veya karmaşık yapılar yalnızca "ileride lazım olabilir" düşüncesiyle projeye eklenmeyecektir.

YAGNI (You Aren't Gonna Need It) prensibi temel alınacaktır.

---

## 3.4 Gereksiz Özellik Geliştirme

Sadece teknik olarak mümkün olduğu için yeni özellik eklenmeyecektir.

Her yeni özellik aşağıdaki sorulara olumlu cevap verebilmelidir:

- Gerçekten ihtiyaç var mı?
- Mevcut mimariye katkı sağlıyor mu?
- Öğrenme hedefleriyle uyumlu mu?
- Bakım maliyetini haklı çıkarıyor mu?

---

## 3.5 Tek Seferde Mükemmel Sistem Oluşturma

Framework ilk sürümde tüm AI Agent yeteneklerine sahip olmayacaktır.

Bunun yerine küçük, anlaşılır ve sağlam temeller üzerine inşa edilecektir.

Her yeni özellik mevcut mimariyi bozmadan kademeli olarak eklenecektir.

---

## 3.6 Üretim Ortamına Hazır Bir Ürün Geliştirmek

Bu projenin amacı ticari kullanıma hazır bir ürün geliştirmek değildir.

Bunun yerine üretim kalitesine yakın mühendislik yaklaşımları kullanılarak sürdürülebilir ve profesyonel bir yazılım mimarisi oluşturulacaktır.

Odak noktası ürün değil, mühendislik kalitesidir.

# Proje Kuralları

Bu proje boyunca aşağıdaki kurallar uygulanacaktır.

## Kural 1

Kod yazmadan önce mimari karar alınacaktır.

---

## Kural 2

Yeni bir bileşen geliştirilmeden önce ilgili dokümantasyon hazırlanacaktır.

---

## Kural 3

Hiçbir sınıfın sorumluluğu belirsiz bırakılmayacaktır.

---

## Kural 4

Kod tekrarından önce okunabilirlik değerlendirilecektir.

---

## Kural 5

Her önemli mimari karar Decision Log'a işlenecektir.

---

## Kural 6

Bir bileşenin sorumluluğu değişiyorsa önce doküman güncellenecek, ardından kod değiştirilecektir.

---

## Kural 7

Hazır çözüm kullanmadan önce problemin kendisi anlaşılacaktır.

# 5. Temel Tasarım Prensipleri

Bu bölüm, proje boyunca uygulanacak temel yazılım tasarım prensiplerini tanımlar.

Burada belirtilen prensipler yalnızca teorik bilgiler değildir. Proje içerisinde geliştirilecek her bileşen bu kurallara uygun olarak tasarlanacaktır.

Yeni bir mimari karar alınırken veya mevcut yapı değiştirilirken bu bölüm referans alınmalıdır.

---

## 5.1 Single Responsibility Principle (SRP)

Her sınıf yalnızca tek bir sorumluluğa sahip olmalıdır.

Bir sınıfın değişmesi için yalnızca tek bir sebep bulunmalıdır.

Örnekler:

- Brain yalnızca karar verir.
- Registry yalnızca Tool kayıtlarını yönetir.
- Orchestrator yalnızca iş akışını yönetir.
- Tool yalnızca kendisine ait görevi yerine getirir.

Bir sınıfa yeni bir özellik eklenmeden önce aşağıdaki soru sorulmalıdır:

"Bu gerçekten bu sınıfın görevi mi?"

---

## 5.2 Separation of Concerns

Her katman yalnızca kendi problemiyle ilgilenmelidir.

Örneğin;

- API katmanı HTTP istekleriyle ilgilenir.
- Orchestrator sistem akışını yönetir.
- Brain karar verir.
- Tool işlemi gerçekleştirir.
- Service dış sistemlerle iletişim kurar.

Bir katman başka bir katmanın sorumluluğunu üstlenmemelidir.

---

## 5.3 Low Coupling

Bileşenler arasındaki bağımlılık minimum seviyede tutulacaktır.

Bir bileşende yapılan değişiklik mümkün olduğunca diğer bileşenleri etkilememelidir.

Bu sayede sistem daha kolay test edilebilir, geliştirilebilir ve bakım yapılabilir hale gelir.

---

## 5.4 High Cohesion

Her bileşen kendi göreviyle ilgili işlemleri aynı yerde toplamalıdır.

İlgisiz davranışlar aynı sınıf içerisinde bulunmamalıdır.

---

## 5.5 Composition Over Inheritance

Mümkün olduğunca kalıtım yerine bileşenlerin birlikte çalışması tercih edilecektir.

Kalıtım yalnızca gerçekten ortak davranış paylaşılması gerektiğinde kullanılacaktır.

---

## 5.6 Explicit Design

Sistemde gerçekleşen önemli davranışlar mümkün olduğunca açık şekilde tanımlanacaktır.

Gizli davranışlardan, sihirli metodlardan ve anlaşılması zor otomatik mekanizmalardan kaçınılacaktır.

Kodun okunabilirliği, kısa olmasından daha önemlidir.

---

## 5.7 YAGNI (You Aren't Gonna Need It)

Henüz ihtiyaç duyulmayan özellikler yalnızca gelecekte kullanılabilir düşüncesiyle projeye eklenmeyecektir.

Her yeni yapı gerçek bir ihtiyaç sonucunda geliştirilecektir.

---

## 5.8 KISS (Keep It Simple)

Problemi çözen en basit tasarım tercih edilecektir.

Gereksiz karmaşıklık oluşturacak soyutlamalardan kaçınılacaktır.

---

## 5.9 Genişletilebilirlik

Yeni özelliklerin sisteme minimum değişiklik ile eklenebilmesi hedeflenmektedir.

Yeni bir Tool, Service veya Memory türü eklemek mevcut mimariyi değiştirmeyi gerektirmemelidir.

---

## 5.10 Dokümantasyon Önceliği

Mimariyi etkileyen önemli kararlar önce bu dokümana işlenecek, ardından implementasyona geçilecektir.

Kod ile doküman arasında çelişki oluşursa öncelikle doküman güncellenecek, daha sonra kod düzenlenecektir.

# 6. Genel Mimari (High-Level Architecture)

Framework, katmanlı (Layered Architecture) bir yapı üzerine inşa edilmiştir.

Her katman yalnızca kendi sorumluluk alanındaki işlemleri gerçekleştirir ve bir sonraki katmana kontrolü devreder. Böylece sistem bileşenleri birbirinden bağımsız geliştirilebilir, test edilebilir ve genişletilebilir.

## Genel Akış

```text
User
        │
        ▼
FastAPI Endpoint
        │
        ▼
Orchestrator
        │
        ▼
Brain
        │
        ▼
BrainResponse
        │
        ▼
Orchestrator
        │
        ▼
Registry
        │
        ▼
Tool
        │
        ▼
Service
        │
        ▼
ToolResult
        │
        ▼
Orchestrator
        │
        ▼
HTTP Response
```

## Akışın Açıklaması

1. Kullanıcı isteği API katmanına ulaşır.
2. API katmanı isteği `Context` nesnesine dönüştürür ve `Orchestrator`'a iletir.
3. `Orchestrator`, isteğin nasıl işleneceğine karar vermesi için `Brain`'e başvurur.
4. `Brain`, `Context`'i analiz ederek bir `BrainResponse` üretir.
5. Eğer bir Tool kullanılması gerekiyorsa, `Orchestrator` ilgili Tool'u `Registry` üzerinden elde eder.
6. Seçilen Tool işlemini gerçekleştirirken ihtiyaç duyduğu altyapı işlemleri için gerekli `Service` bileşenlerini kullanır.
7. Tool, işlemin sonucunu standart bir `ToolResult` nesnesi olarak döndürür.
8. `Orchestrator`, sonucu uygun formata dönüştürerek API katmanına iletir.
9. API katmanı HTTP cevabını kullanıcıya döndürür.

## Temel Mimari Kararlar

- API yalnızca HTTP katmanından sorumludur.
- Orchestrator sistemin iş akışını yönetir.
- Brain yalnızca karar verir.
- Brain, Registry'nin varlığını bilmez.
- Brain hiçbir Tool'u doğrudan çalıştırmaz.
- Registry yalnızca Tool kayıtlarını yönetir.
- Tool'lar birbirlerini çağırmaz.
- Tool'lar yalnızca gerekli Service bileşenlerini kullanabilir.
- Service katmanı iş mantığı içermez; yalnızca altyapı servislerini sağlar.
- Sistemde Tool çalıştırma kararı yalnızca Brain tarafından verilir.
- Tool'un ne zaman ve nasıl çalıştırılacağına ise Orchestrator karar verir.

# 7. Klasör Yapısı

Proje, sorumlulukların birbirinden ayrıldığı katmanlı bir klasör yapısı kullanmaktadır.

Her klasör belirli bir sorumluluk alanını temsil eder ve farklı katmanlardaki bileşenlerin birbirine karışmasını engeller.

```text
agentproje/
│
├── agent/
│   ├── brain.py
│   ├── orchestrator.py
│   ├── registry.py
│   └── memory_manager.py
│   └── agent_response.py

├── api/
│   └── endpoints.py
│
├── config/
│   └── settings.py
│
├── core/
│   ├── base_tool.py
│   └── exceptions.py
│
├── memory/
│
├── models/
│   ├── brain_response.py
│   ├── context.py
│   ├── schemas.py
│   └── tool_result.py
│
├── prompts/
│   ├── brain_prompt.py
│   ├── pdf_qa_prompt.py
│   └── document_analysis_prompt.py
│
├── services/
│   ├── embedding.py
│   ├── llm.py
│   ├── pdf_loader.py
│   └── vector_store.py
│
├── tools/
│   ├── document_analysis.py
│   └── pdf_qa.py
│
└── main.py
```

## agent/

Framework'ün çekirdeğini oluşturan bileşenleri içerir.

Bu klasörde sistemin iş akışını yöneten ana bileşenler bulunur.

- Brain
- Orchestrator
- Registry
- MemoryManager

---

## api/

HTTP katmanını içerir.

API yalnızca dış dünyadan gelen istekleri sisteme iletir ve dönen sonucu kullanıcıya döndürür.

İş mantığı içermez.

---

## config/

Uygulamanın yapılandırma dosyalarını içerir.

Ortam değişkenleri, ayarlar ve konfigürasyonlar bu katmanda yönetilir.

---

## core/

Framework içerisinde ortak kullanılan temel soyutlamaları içerir.

Bu klasörde uygulamanın temel yapı taşları bulunur.

Örneğin;

- Base sınıflar
- Ortak exception yapıları

---

## memory/

Framework'ün bellek mekanizmalarına ait implementasyonlar için ayrılmış klasördür.

İlk sürümlerde boş kalabilir.

---

## models/

Katmanlar arasında taşınan veri modellerini içerir.

Bu modeller iş mantığı içermez.

Yalnızca veri taşımak amacıyla kullanılır.

Örneğin;

- Context
- BrainResponse
- ToolResult

---

## prompts/

LLM ile iletişim kurulurken kullanılan prompt tanımlarını içerir.

Prompt'lar koddan ayrılarak merkezi bir yapıda yönetilir.

---

## services/

Altyapı servislerini içerir.

Bu katmandaki bileşenler dış sistemlerle iletişim kurar.

Örneğin;

- LLM
- Embedding
- Vector Store
- PDF Loader

Service katmanı karar vermez ve iş akışı yönetmez.

---

## tools/

Framework tarafından çalıştırılabilen Tool implementasyonlarını içerir.

Her Tool tek bir görevi yerine getirir ve ortak BaseTool arayüzünü uygular.

---

## main.py

Uygulamanın başlangıç noktasıdır.

Framework'ün başlatılması, gerekli bileşenlerin oluşturulması ve API'nin ayağa kaldırılması bu dosyadan gerçekleştirilir.

# ============================================================================

# 8. CONTEXT SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                                    |
| ------------ | ---------------------------------------- |
| Katman       | Models                                   |
| Dosya        | `models/context.py`                      |
| Public Class | `Context`                                |
| Oluşturan    | API                                      |
| Okuyan       | Orchestrator, Brain, Tool, MemoryManager |
| Güncelleyen  | Yalnızca Orchestrator                    |
| Yaşam Süresi | Tek Request                              |
| İş Mantığı   | İçermez                                  |

---

# 1. Amacı

`Context`, bir kullanıcı isteği boyunca ihtiyaç duyulan ortak verileri sistem içerisinde taşımak için kullanılan veri modelidir.

Framework içerisindeki tüm bileşenler aynı `Context` nesnesi üzerinden iletişim kurar.

Context yalnızca veri taşır.

İş mantığı içermez.

---

# 2. Neden Var?

İlk bakışta yalnızca kullanıcı mesajını fonksiyon parametresi olarak geçirmek yeterli gibi görünse de framework büyüdükçe aynı istek boyunca farklı bilgiler de taşınacaktır.

Örneğin;

- Kullanıcının mesajı
- Kullanıcının yüklediği PDF dosyasının yolu
- Çalıştırılan Tool'un sonucu
- Gelecekte eklenecek ek bağlam bilgileri

Bu bilgileri onlarca parametre olarak taşımak yerine tek bir model altında toplamak mimariyi daha okunabilir ve sürdürülebilir hale getirir.

---

# 3. Sistemdeki Konumu

```text
HTTP Request
      │
      ▼
API
      │
      ▼
Context
      │
      ▼
Orchestrator
      │
 ┌────┴────┐
 ▼         ▼
Brain     Tool
      │
      ▼
HTTP Response
```

Context, request boyunca sistem içerisinde dolaşan ortak veri modelidir.

---

# 4. Veri Yapısı

İlk sürümde Context aşağıdaki alanları içerir.

```python
class Context(BaseModel):

    user_input: str

    pdf_path: str | None = None

    tool_result: ToolResult | None = None
```

### Alan Açıklamaları

#### user_input

Kullanıcının sisteme gönderdiği mesajdır.

Bu alan API tarafından oluşturulur ve request boyunca değiştirilmez.

Örnek;

```text
"What is Retrieval Augmented Generation?"
```

---

#### pdf_path

Kullanıcının yüklediği PDF dosyasının sistem üzerindeki yoludur.

Bu alan API tarafından oluşturulur.

PDF kullanan Tool'lar bu alan üzerinden ilgili dosyaya erişir.

PDF gerektirmeyen isteklerde `None` olabilir.

Örnek;

```text
uploads/research_paper.pdf
```

#### tool_result

Framework içerisinde en son çalıştırılan Tool'un sonucunu saklar.

İlk Brain çağrısında bu alan `None` değerindedir.

Bir Tool çalıştırıldıktan sonra Orchestrator tarafından güncellenir.

İkinci Brain çağrısı bu alanı okuyarak kullanıcıya gönderilecek nihai cevabı oluşturur.

Örnek;

```python
ToolResult(
    success=True,
    output="..."
)
```

---

# 5. Girdi Formatı

API tarafından oluşturulur.

Örnek;

```python
Context(
    user_input="Summarize this PDF.",
    pdf_path="uploads/paper.pdf"
)
```

İlk oluşturulduğunda;

```python
Context(
    user_input="Summarize this PDF.",
    pdf_path="uploads/paper.pdf",
    tool_result=None
)
```

şeklindedir.

---

# 6. Çıktı Formatı

Context herhangi bir çıktı üretmez.

Yalnızca sistem içerisindeki bileşenlere aktarılır.

---

# 7. Public API

```python
class Context(BaseModel)
```

Public metod içermez.

Yalnızca veri modeli olarak kullanılır.

---

# 8. Yaşam Döngüsü

1. HTTP isteği gelir.
2. API kullanıcı mesajı ve PDF yolunu kullanarak Context oluşturur.
3. Orchestrator Brain'i çalıştırır.
4. Tool çalıştırılması gerekiyorsa Orchestrator Tool'u çalıştırır.
5. Orchestrator tool_result alanını günceller.
6. Güncellenmiş Context ikinci Brain çağrısında tekrar kullanılır.
7. Response üretildikten sonra Context'in yaşam döngüsü sona erer.

Her request kendine ait yeni bir Context oluşturur.

---

# 9. Erişim Kuralları

## Oluşturabilir

- API

## Okuyabilir

- Orchestrator
- Brain
- Tool
- MemoryManager

## Güncelleyebilir

- Yalnızca Orchestrator

## Güncelleyemez

- Brain
- Tool
- Registry
- Service

Framework içerisinde Context üzerinde yazma işlemi yalnızca Orchestrator tarafından yapılmalıdır.

---

# 10. Validasyon Kuralları

- `user_input` boş olmamalıdır.
- `tool_result` yalnızca `ToolResult` veya `None` olabilir.
- Veri doğrulama işlemleri Pydantic tarafından gerçekleştirilir.
- pdf_path boş olabilir (`None`).
- Tool gerektiriyorsa ilgili Tool çalıştırılmadan önce pdf_path alanı doğrulanmalıdır.

---

# 11. Bağımlılıklar

Bağımlıdır;

- Pydantic
- ToolResult

Bağımlı değildir;

- Brain
- Registry
- Tool
- Service
- API

Context hiçbir framework bileşenini tanımaz.

---

# 12. Sorumlulukları

- Kullanıcı isteğini temsil etmek.
- Request boyunca ortak verileri taşımak.
- Katmanlar arasında ortak veri modeli olmak.

---

# 13. Sorumlu Olmadığı İşler

Context;

- Karar vermez.
- Tool çalıştırmaz.
- Prompt oluşturmaz.
- LLM çağırmaz.
- Memory yönetmez.
- Veri işlemez.

---

# 14. Tasarım Kararları

- Context mümkün olduğunca basit tutulacaktır.
- İş mantığı içermeyecektir.
- Mutable olacaktır.
- Güncelleme yetkisi yalnızca Orchestrator'da olacaktır.
- Tool sonucu `tool_result` alanında saklanacaktır.
- Gerçekten ihtiyaç duyulmayan alanlar önceden eklenmeyecektir (YAGNI).

---

# 15. Alternatif Tasarımlar

## Her metodun ayrı parametre alması

**Reddedildi.**

Sebep;

Framework büyüdükçe metod imzaları sürekli değişecektir.

---

## dict kullanılması

**Reddedildi.**

Sebep;

- Tip güvenliği yoktur.
- Validation yapılamaz.
- IDE desteği zayıftır.

---

## Immutable Context

**Şimdilik tercih edilmedi.**

Sebep;

Öğrenme odaklı bu proje için gereksiz karmaşıklık oluşturacaktır.

İleride ihtiyaç duyulursa yeniden değerlendirilebilir.

---

# 16. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda aşağıdaki alanlar eklenebilir.

- conversation_history
- metadata
- session_id
- memory_context

Bu alanlar yalnızca gerçekten ihtiyaç duyulduğunda eklenecektir.

---

# 17. Implementasyon Notları

- `Context`, Pydantic `BaseModel` kullanılarak geliştirilecektir.
- Public metod içermeyecektir.
- Framework içerisindeki tüm katmanlar aynı `Context` modelini kullanacaktır.
- `tool_result` varsayılan olarak `None` olacaktır.
- Aynı Context nesnesi request boyunca taşınacaktır.
- pdf_path varsayılan olarak None olacaktır.

# ============================================================================

# 9. BRAIN RESPONSE SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                      |
| ------------ | -------------------------- |
| Katman       | Models                     |
| Dosya        | `models/brain_response.py` |
| Public Class | `BrainResponse`            |
| Oluşturan    | Brain                      |
| Okuyan       | Orchestrator               |
| Yaşam Süresi | Tek Request                |
| İş Mantığı   | İçermez                    |

---

# 1. Amacı

`BrainResponse`, Brain tarafından verilen kararı temsil eden veri modelidir.

Brain, düşünme işlemini tamamladıktan sonra aldığı kararı doğrudan bu model ile Orchestrator'a iletir.

Framework içerisinde Brain ile Orchestrator arasındaki tek iletişim modeli BrainResponse'dur.

---

# 2. Neden Var?

Brain'in farklı tiplerde veri döndürmesi framework'ü karmaşık hale getirir.

Örneğin;

- String
- Dictionary
- Tool adı
- Boolean

gibi farklı dönüş tipleri yerine her zaman tek bir model kullanılması sistemin okunabilirliğini ve sürdürülebilirliğini artırır.

---

# 3. Sistemdeki Konumu

```text
Context
    │
    ▼
Brain
    │
    ▼
BrainResponse
    │
    ▼
Orchestrator
```

Brain yalnızca BrainResponse üretir.

Orchestrator yalnızca BrainResponse okur.

---

# 4. Veri Yapısı

```python
class BrainResponse(BaseModel):

    decision: DecisionType

    tool_name: str | None = None

    response: str | None = None
```

---

## Alan Açıklamaları

### decision

Brain'in verdiği temel karardır.

Framework içerisindeki bütün akış bu alan üzerinden belirlenir.

---

### tool_name

Yalnızca Brain bir Tool seçtiğinde kullanılır.

Diğer karar türlerinde `None` olacaktır.

Örnek;

```text
pdf_qa
```

---

### response

Kullanıcıya gönderilecek doğal dil cevabıdır.

Yalnızca DIRECT_RESPONSE kararında dolu olacaktır.

Diğer karar türlerinde `None` olacaktır.

---

# 5. DecisionType

```python
class DecisionType(str, Enum):

    DIRECT_RESPONSE = "DIRECT_RESPONSE"

    USE_TOOL = "USE_TOOL"

    ASK_USER = "ASK_USER"
```

---

## DIRECT_RESPONSE

Brain kullanıcıya doğrudan cevap verebilir.

Bu durumda herhangi bir Tool çalıştırılmaz.

Bu karar;

- Basit sohbet
- Selamlaşma
- Tool sonucu oluşturulan nihai cevap

gibi durumlarda kullanılabilir.

---

## USE_TOOL

Brain bir Tool çalıştırılması gerektiğine karar vermiştir.

Bu durumda Orchestrator;

- Registry'den Tool'u alır.
- Tool'u çalıştırır.
- Context'i günceller.
- Brain'i tekrar çağırır.

---

## ASK_USER

İşleme devam edebilmek için kullanıcıdan ek bilgi alınmalıdır.

Örneğin;

> Hangi PDF'yi kastettiğinizi belirtir misiniz?

Bu durumda herhangi bir Tool çalıştırılmaz.

---

# 6. Girdi Formatı

Brain tarafından oluşturulur.

---

# 7. Çıktı Formatı

BrainResponse herhangi bir çıktı üretmez.

Yalnızca Orchestrator tarafından okunur.

---

# 8. Public API

```python
class BrainResponse(BaseModel)
```

Public metod içermez.

Yalnızca veri modeli olarak kullanılır.

---

# 9. Yaşam Döngüsü

1. Brain çalışır.
2. Karar verir.
3. BrainResponse oluşturur.
4. Orchestrator BrainResponse'u okur.
5. Akış ilgili karara göre devam eder.

---

# 10. Validasyon Kuralları

DIRECT_RESPONSE

- response boş olamaz.
- tool_name None olmalıdır.

---

USE_TOOL

- tool_name boş olamaz.
- response None olmalıdır.

---

ASK_USER

- response boş olamaz.
- tool_name None olmalıdır.

---

# 11. Bağımlılıklar

Bağımlıdır;

- Pydantic
- Enum

Bağımlı değildir;

- Brain
- Orchestrator
- Registry
- Tool
- LLM

BrainResponse hiçbir framework bileşenini tanımaz.

---

# 12. Sorumlulukları

- Brain kararını temsil etmek.
- Brain ile Orchestrator arasında standart iletişim modeli olmak.
- Framework içerisinde tek tip karar modeli sağlamak.

---

# 13. Sorumlu Olmadığı İşler

BrainResponse;

- Karar vermez.
- Tool çalıştırmaz.
- Prompt oluşturmaz.
- LLM çağırmaz.
- Context güncellemez.

---

# 14. Tasarım Kararları

- Brain yalnızca BrainResponse döndürür.
- BrainResponse immutable iş mantığı taşımaz.
- Her karar türü DecisionType ile temsil edilir.
- Tool bilgisi yalnızca USE_TOOL kararında bulunur.
- Kullanıcı cevabı yalnızca DIRECT_RESPONSE ve ASK_USER kararlarında bulunur.

---

# 15. Alternatif Tasarımlar

## String döndürülmesi

**Reddedildi.**

Sebep;

Framework içerisinde standart bir kontrat oluşturulamaz.

---

## Dictionary döndürülmesi

**Reddedildi.**

Sebep;

Tip güvenliği ve IDE desteği kaybolur.

---

## Her karar için farklı model oluşturulması

**Reddedildi.**

Sebep;

Karar modellerinin sayısı arttıkça yönetim zorlaşacaktır.

Tek model kullanımı daha sade ve okunabilirdir.

---

# 16. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda;

- confidence_score
- reasoning
- selected_tools
- metadata

alanları eklenebilir.

Bu alanlar mevcut mimariyi değiştirmeden eklenebilir.

---

# 17. Implementasyon Notları

- BrainResponse, Pydantic BaseModel kullanılarak geliştirilecektir.
- Framework içerisindeki bütün Brain kararları bu model üzerinden taşınacaktır.
- DecisionType Enum kullanılacaktır.
- Orchestrator yalnızca BrainResponse okuyacaktır.
- API katmanı BrainResponse'u doğrudan kullanmayacaktır. Nihai kullanıcı cevabı AgentResponse modeli üzerinden döndürülecektir.

# ============================================================================

# 10. TOOL RESULT SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                   |
| ------------ | ----------------------- |
| Katman       | Models                  |
| Dosya        | `models/tool_result.py` |
| Public Class | `ToolResult`            |
| Oluşturan    | Tool                    |
| Okuyan       | Orchestrator            |
| Yaşam Süresi | Tek Tool Çalıştırması   |
| İş Mantığı   | İçermez                 |

---

## 1. Amacı

`ToolResult`, Tool'ların ürettiği sonucu standart bir formatta temsil eden veri modelidir.

Framework içerisindeki tüm Tool'lar başarılı veya başarısız olmalarından bağımsız olarak aynı veri modelini döndürmelidir.

Bu sayede Orchestrator her Tool'u aynı şekilde yönetebilir.

---

## 2. Neden Var?

Framework içerisinde farklı Tool'lar farklı türde çıktılar üretebilir.

Örneğin;

- PDF QA Tool → String
- Document Analysis Tool → Dictionary
- Future Image Tool → Image
- Future Search Tool → List

Her Tool'un farklı tipte veri döndürmesi yerine ortak bir kontrat kullanılması sistemi daha sade ve genişletilebilir hale getirir.

---

## 3. Sistemdeki Konumu

```text
Tool
   │
   ▼
ToolResult
   │
   ▼
Orchestrator
```

Tool ile Orchestrator arasındaki iletişim yalnızca `ToolResult` üzerinden gerçekleşir.

---

## 4. Veri Yapısı

```python
class ToolResult(BaseModel):
    success: bool
    output: Any | None = None
    error: str | None = None
```

### Alan Açıklamaları

#### success

Tool'un başarılı çalışıp çalışmadığını belirtir.

Bu alan zorunludur.

---

#### output

Tool'un ürettiği çıktıdır.

Başarılı çalışmalarda kullanılır.

Başarısız durumda `None` olmalıdır.

---

#### error

Başarısız çalışmalarda hata mesajını içerir.

Başarılı çalışmalarda `None` olmalıdır.

---

## 5. Girdi Formatı

Tool tarafından oluşturulur.

---

## 6. Çıktı Formatı

Orchestrator tarafından okunur.

Başarılı örnek:

```python
ToolResult(
    success=True,
    output="PDF başarıyla özetlendi."
)
```

Başarısız örnek:

```python
ToolResult(
    success=False,
    error="PDF okunamadı."
)
```

---

## 7. Public API

```python
class ToolResult(BaseModel)
```

Public metod içermez.

---

## 8. Yaşam Döngüsü

1. Tool çalışır.
2. Sonuç oluşturulur.
3. ToolResult döndürülür.
4. Orchestrator sonucu işler.
5. Yaşam döngüsü sona erer.

---

## 9. Erişim Kuralları

### Oluşturabilir

- Tool

### Okuyabilir

- Orchestrator

### Güncelleyebilir

Hiçbir bileşen güncellememelidir.

ToolResult oluşturulduktan sonra değiştirilmemelidir.

---

## 10. Validasyon Kuralları

Geçerli kombinasyonlar

### Başarılı Sonuç

```python
success=True
output != None
error = None
```

---

### Başarısız Sonuç

```python
success=False
output = None
error != None
```

---

Geçersiz kombinasyonlar

```python
success=True
output=None
```

```python
success=False
error=None
```

```python
success=True
error != None
```

```python
success=False
output != None
```

Implementasyon sırasında bu kurallar doğrulanmalıdır.

---

## 11. Bağımlılıklar

Bağımlıdır;

- Pydantic

Bağımlı değildir;

- Brain
- Registry
- Tool
- Service
- API

ToolResult hiçbir framework bileşenini tanımaz.

---

## 12. Sorumlulukları

- Tool çıktısını temsil etmek.
- Tool ile Orchestrator arasında ortak kontrat oluşturmak.
- Başarılı ve başarısız sonuçları standartlaştırmak.

---

## 13. Sorumlu Olmadığı İşler

ToolResult;

- Tool çalıştırmaz.
- Karar vermez.
- Exception yönetmez.
- İş akışını yönetmez.

---

## 14. Tasarım Kararları

- Tüm Tool'lar aynı veri modelini döndürecektir.
- Beklenen hatalar exception yerine ToolResult ile temsil edilecektir.
- output farklı tiplerde veri taşıyabileceği için `Any` olarak tanımlanacaktır.
- ToolResult yalnızca veri modeli olacaktır.

---

## 15. Alternatif Tasarımlar

### Exception kullanılması

Her Tool'un hata durumunda exception fırlatması.

**Reddedildi.**

Sebep;

Orchestrator sürekli try/except kullanmak zorunda kalacaktır.

Framework genelinde ortak davranış sağlamak zorlaşacaktır.

---

### Her Tool'un farklı tipte veri döndürmesi

Örneğin;

- String
- Dict
- List

**Reddedildi.**

Sebep;

Orchestrator her Tool için farklı kontrol yapmak zorunda kalacaktır.

---

## 16. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda;

- execution_time
- token_usage
- warnings
- logs

gibi alanlar eklenebilir.

Bu alanlar yalnızca gerçekten ihtiyaç duyulduğunda eklenecektir.

---

## 17. Implementasyon Notları

- `ToolResult`, Pydantic `BaseModel` kullanılarak geliştirilecektir.
- Public metod içermeyecektir.
- Framework içerisindeki tüm Tool'lar aynı `ToolResult` modelini döndürecektir.
- Beklenen hatalar mümkün olduğunca exception yerine `ToolResult` ile temsil edilecektir.

# ============================================================================

# 11. BASE TOOL SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                     |
| ------------ | ------------------------- |
| Katman       | Core                      |
| Dosya        | `core/base_tool.py`       |
| Public Class | `BaseTool`                |
| Tür          | Abstract Base Class (ABC) |
| Alt Sınıflar | Tüm Tool'lar              |
| İş Mantığı   | İçermez                   |

---

## 1. Amacı

`BaseTool`, framework içerisinde geliştirilecek tüm Tool'ların uyması gereken ortak standartları tanımlar.

Her Tool aynı temel yapıya sahip olmalı ve aynı çalışma prensibini izlemelidir.

BaseTool bu ortak sözleşmeyi (contract) oluşturur.

---

## 2. Neden Var?

Framework büyüdükçe çok sayıda Tool geliştirilecektir.

Örneğin;

- PDFQATool
- DocumentAnalysisTool
- SearchTool
- ImageTool
- DatabaseTool

Her geliştirici Tool'u kendi istediği şekilde yazarsa framework ortak bir standart sağlayamaz.

BaseTool bu problemi çözmek için oluşturulmuştur.

---

## 3. Sistemdeki Konumu

```text
              BaseTool
                  ▲
      ┌───────────┼────────────┐
      │           │            │
      ▼           ▼            ▼
 PDFQATool   SearchTool   ImageTool
```

Registry yalnızca BaseTool'u tanır.

Hangi Tool'un çalıştırıldığıyla ilgilenmez.

---

## 4. Yapısı

```python
class BaseTool(ABC):

    name: str

    description: str

    @abstractmethod
    async def execute(
        self,
        context: Context
    ) -> ToolResult:
        ...
```

---

## 5. Alan Açıklamaları

### name

Tool'un benzersiz ismidir.

Her Tool farklı bir isim kullanmalıdır.

Örnek;

```python
name = "pdf_qa"
```

Registry Tool'u bu isim üzerinden bulacaktır.

---

### description

Tool'un ne yaptığını açıklayan kısa metindir.

Örnek;

```python
description = "Answers questions about uploaded PDF documents."
```

Bu bilgi ileride Brain tarafından Tool seçiminde kullanılacaktır.

---

### execute()

Tool'un çalıştırıldığı ana metoddur.

Framework içerisindeki her Tool bu metodu implement etmek zorundadır.

---

## 6. Girdi Formatı

```python
Context
```

Her Tool yalnızca Context alacaktır.

Ek parametre kabul edilmeyecektir.

Gerekli tüm bilgiler Context içerisinde bulunmalıdır.

---

## 7. Çıktı Formatı

```python
ToolResult
```

Her Tool yalnızca ToolResult döndürmelidir.

Framework içerisinde farklı dönüş tipleri kullanılmayacaktır.

---

## 8. Public API

```python
name

description

execute()
```

Framework dış dünyaya yalnızca bu üç üyeyi garanti eder.

---

## 9. Yaşam Döngüsü

1. Tool oluşturulur.
2. Registry'ye kayıt edilir.
3. Orchestrator Tool'u Registry'den alır.
4. execute() çağrılır.
5. ToolResult döndürülür.

---

## 10. Erişim Kuralları

### BaseTool'dan kalıtım almak zorundadır

Framework'e eklenecek tüm Tool'lar BaseTool'dan türemelidir.

---

### execute() metodu zorunludur

Her Tool execute metodunu implement etmek zorundadır.

---

### name zorunludur

Her Tool benzersiz bir name alanına sahip olmalıdır.

---

### description zorunludur

Her Tool kısa bir açıklama tanımlamalıdır.

---

## 11. Validasyon Kuralları

- name boş olamaz.
- description boş olamaz.
- execute mutlaka implement edilmelidir.
- execute async olmalıdır.
- execute Context almalıdır.
- execute ToolResult döndürmelidir.

---

## 12. Bağımlılıklar

BaseTool yalnızca;

- Context
- ToolResult
- ABC

yapılarını bilir.

Başka hiçbir framework bileşenini bilmez.

---

## 13. Sorumlulukları

- Tool standartlarını belirlemek.
- Framework içerisinde ortak Tool kontratı oluşturmak.
- Tüm Tool'ların aynı API'ye sahip olmasını sağlamak.

---

## 14. Sorumlu Olmadığı İşler

BaseTool;

- Tool çalıştırmaz.
- Registry yönetmez.
- Brain ile iletişim kurmaz.
- LLM çağırmaz.
- İş mantığı içermez.

---

## 15. Tasarım Kararları

- BaseTool bir Abstract Base Class olacaktır.
- execute metodu abstract olacaktır.
- execute async olacaktır.
- Tüm Tool'lar aynı API'yi kullanacaktır.
- name ve description zorunlu olacaktır.
- name ve description class attribute olarak tanımlanacaktır.
- Constructor zorunlu değildir.
- Tool geliştiricileri ihtiyaç duyarsa kendi constructor'larını yazabilir.

---

## 16. Alternatif Tasarımlar

### Her Tool'un bağımsız yazılması

**Reddedildi.**

Sebep;

Framework ortak standart sağlayamaz.

Registry her Tool'u ayrı ayrı tanımak zorunda kalır.

---

### execute yerine farklı metod isimleri kullanılması

Örneğin;

- run()
- search()
- process()

**Reddedildi.**

Sebep;

Framework tek bir giriş noktası kullanmalıdır.

---

### Property kullanılması

Örneğin;

```python
@property
def name(...)
```

**Reddedildi.**

Sebep;

name ve description sabit bilgilerdir.

Dinamik olarak hesaplanmaları gerekmez.

Bu nedenle class attribute kullanılacaktır.

---

## 17. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- version
- author
- tags
- category

gibi alanlar eklenebilir.

Bu alanlar yalnızca gerçek bir ihtiyaç oluştuğunda eklenecektir.

---

## 18. Implementasyon Notları

- Python `abc` modülü kullanılacaktır.
- `BaseTool`, doğrudan örneklenmeyecektir.
- Framework içerisindeki tüm Tool'lar BaseTool'dan türeyecektir.
- Registry yalnızca BaseTool tipini tanıyacaktır.

# ============================================================================

# 12. REGISTRY SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                   |
| ------------ | ----------------------- |
| Katman       | Agent                   |
| Dosya        | `agent/registry.py`     |
| Public Class | `Registry`              |
| Oluşturan    | main.py                 |
| Okuyan       | Orchestrator            |
| Yaşam Süresi | Uygulama Süresi Boyunca |
| İş Mantığı   | İçermez                 |

---

## 1. Amacı

`Registry`, framework içerisinde bulunan tüm Tool'ların merkezi kayıt sistemidir.

Framework içerisindeki Tool'lar Registry'ye bir kez kayıt edilir ve ihtiyaç duyulduğunda Orchestrator tarafından Registry üzerinden alınır.

Registry yalnızca Tool yönetiminden sorumludur.

---

## 2. Neden Var?

Framework büyüdükçe Tool sayısı artacaktır.

Örneğin;

- PDFQATool
- DocumentAnalysisTool
- SearchTool
- ImageTool

Orchestrator'ın bütün Tool'ları tek tek tanıması sürdürülebilir değildir.

Registry bu bağımlılığı ortadan kaldırır.

Orchestrator yalnızca Registry'yi bilir.

Registry ise bütün Tool'ları bilir.

---

## 3. Sistemdeki Konumu

```text
                 main.py
                     │
                     ▼
                 Registry
                     ▲
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
   PDFQATool   SearchTool   ImageTool
                     ▲
                     │
                Orchestrator
```

Tool'lar uygulama başlatılırken Registry'ye kayıt edilir.

İş akışı sırasında Orchestrator gerekli Tool'u Registry üzerinden alır.

---

## 4. Veri Yapısı

```python
class Registry:

    _tools: dict[str, BaseTool]
```

Registry yalnızca Tool nesnelerini saklar.

Dictionary'nin;

- Key değeri Tool'un `name` alanıdır.
- Value değeri Tool nesnesidir.

Örnek;

```python
{
    "pdf_qa": PDFQATool(...),
    "document_analysis": DocumentAnalysisTool(...)
}
```

---

## 5. Girdi Formatı

### register()

```python
register(tool: BaseTool)
```

Registry yalnızca BaseTool'dan türemiş Tool'ları kabul eder.

---

### get()

```python
get(name: str)
```

Tool adı alınır.

---

## 6. Çıktı Formatı

### register()

```python
None
```

---

### get()

```python
BaseTool
```

---

### list_tools()

```python
list[BaseTool]
```

---

## 7. Public API

```python
register(tool)

get(name)

list_tools()
```

Framework dışında yalnızca bu metodlar kullanılacaktır.

---

## 8. Yaşam Döngüsü

1. Registry oluşturulur.
2. Tool'lar Registry'ye kayıt edilir.
3. Orchestrator gerekli Tool'u Registry'den alır.
4. Uygulama kapanıncaya kadar Registry aynı Tool nesnelerini saklar.

Registry uygulama boyunca tek kez oluşturulur.

---

## 9. Erişim Kuralları

### Oluşturabilir

- main.py

---

### Kayıt Yapabilir

- main.py

---

### Okuyabilir

- Orchestrator

---

### Güncelleyebilir

Hiçbir bileşen Tool'u değiştiremez.

Yalnızca yeni Tool kaydı yapılabilir.

---

## 10. Validasyon Kuralları

- Aynı isimde iki Tool kayıt edilemez.
- Yalnızca BaseTool'dan türeyen sınıflar kayıt edilebilir.
- Kayıtlı olmayan Tool istenirse hata oluşturulmalıdır.

---

## 11. Bağımlılıklar

Bağımlıdır;

- BaseTool

Bağımlı değildir;

- Brain
- Context
- ToolResult
- Service
- LLM

Registry yalnızca Tool'ları bilir.

---

## 12. Sorumlulukları

- Tool kayıtlarını yönetmek.
- Tool'ları isimlerine göre döndürmek.
- Framework içerisindeki Tool kataloğunu tutmak.

---

## 13. Sorumlu Olmadığı İşler

Registry;

- Tool çalıştırmaz.
- Karar vermez.
- Brain ile iletişim kurmaz.
- Context'i yönetmez.
- LLM çağırmaz.
- İş akışını yönetmez.

---

## 14. Tasarım Kararları

- Registry Tool instance'larını saklayacaktır.
- Tool sınıfları (class) değil, oluşturulmuş nesneler kayıt edilecektir.
- Tool'lar dictionary içerisinde saklanacaktır.
- Registry singleton olmayacaktır.
- Registry yalnızca BaseTool tipini tanıyacaktır.

---

## 15. Alternatif Tasarımlar

### Tool class'larını saklamak

Örneğin;

```python
registry.register(PDFQATool)
```

**Reddedildi.**

Sebep;

Bazı Tool'lar constructor üzerinden bağımlılık alacaktır.

Registry bu nesneleri oluşturmakla ilgilenmemelidir.

---

### Liste kullanılması

```python
list[BaseTool]
```

**Reddedildi.**

Sebep;

Tool adına göre arama O(n) olacaktır.

Dictionary kullanımı O(1) erişim sağlar.

---

### String ve Tool birlikte göndermek

```python
register("pdf_qa", tool)
```

**Reddedildi.**

Sebep;

Tool zaten kendi adını bilir.

Aynı bilginin iki farklı yerde tutulması "Single Source of Truth" ilkesine aykırıdır.

---

### Singleton Registry

**Şimdilik tercih edilmedi.**

Sebep;

Normal sınıf olarak tasarlanması test yazmayı kolaylaştırır ve daha esnek bir mimari sağlar.

---

## 16. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda;

- Tool kategorileri
- Tool etiketleri
- Tool versiyonları

gibi bilgiler Registry tarafından yönetilebilir.

---

## 17. Implementasyon Notları

- Registry içerisinde Tool'lar dictionary yapısında tutulacaktır.
- Key olarak Tool'un `name` alanı kullanılacaktır.
- Value olarak Tool instance'ı saklanacaktır.
- Registry Tool oluşturmayacak, yalnızca hazır oluşturulmuş Tool'ları kayıt edecektir.
- Framework içerisindeki tüm Tool erişimleri Registry üzerinden gerçekleştirilecektir.

# ============================================================================

# 13. BRAIN SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                   |
| ------------ | ----------------------- |
| Katman       | Agent                   |
| Dosya        | `agent/brain.py`        |
| Public Class | `Brain`                 |
| Oluşturan    | `main.py`               |
| Okuyan       | `Orchestrator`          |
| Yaşam Süresi | Uygulama Süresi Boyunca |
| İş Mantığı   | İçerir                  |

---

## 1. Amacı

`Brain`, framework'ün karar mekanizmasını temsil eder.

Görevi, mevcut `Context`'i analiz ederek sistemin bir sonraki adımına karar vermektir.

Brain herhangi bir Tool çalıştırmaz.

Herhangi bir iş mantığını kendisi gerçekleştirmez.

Yalnızca karar verir.

---

## 2. Neden Var?

Framework içerisinde;

- Tool seçimi
- Kullanıcıya doğrudan cevap verilmesi
- Tool sonucunun kullanıcıya uygun hale getirilmesi

gibi kararlar tek bir merkezden verilmelidir.

Bu sorumluluk Brain'e aittir.

---

## 3. Sistemdeki Konumu

```text
                    Context
                       │
                       ▼
                 Orchestrator
                       │
                       ▼
                     Brain
                ┌──────┴──────┐
                │             │
                ▼             ▼
          Registry         LLM Service
                │
                ▼
         BrainResponse
(USE_TOOL / DIRECT_RESPONSE / ASK_USER)
```

Brain yalnızca karar verir.

Kararın uygulanması Orchestrator tarafından gerçekleştirilir.

---

## 4. Çalışma Modları

Brain iki farklı modda çalışır.

### Routing Mode

Henüz hiçbir Tool çalıştırılmamıştır.

```python
context.tool_result is None
```

Bu durumda Brain;

- Tool gerekli mi?
- Gerekmiyorsa kullanıcıya doğrudan cevap verilebilir mi?
- Kullanıcıdan ek bilgi istenmeli mi?

kararını verir.

Bu mod sonunda Brain aşağıdaki kararlardan yalnızca birini döndürür.

- USE_TOOL
- DIRECT_RESPONSE
- ASK_USER

---

### Response Mode

Bir Tool çalıştırılmıştır.

```python
context.tool_result != None
```

Bu durumda Brain, `Context` içerisinde bulunan `tool_result` alanını analiz eder ve kullanıcıya gönderilecek nihai cevabı üretir.

Bu mod sonunda Brain her zaman `DIRECT_RESPONSE` kararı döndürür.

İkinci Brain çağrısında tekrar Tool seçimi yapılmaz.

---

## 5. Veri Akışı

### İlk Brain Çağrısı

```text
Context
      │
      ▼
Routing Prompt
      │
      ▼
LLM
      │
      ▼
BrainResponse
```

---

### Tool Sonrası

```text
Context
      │
      ▼
tool_result
      │
      ▼
Response Prompt
      │
      ▼
LLM
      │
      ▼
BrainResponse
(DIRECT_RESPONSE)
```

---

## 6. Public API

```python
async def think(
    context: Context
) -> BrainResponse
```

Brain'in dışarıya açtığı tek public metot budur.

Framework içerisindeki bütün karar mekanizması bu metot üzerinden yürütülür.

---

## 7. Private Metotlar

```python
_build_routing_prompt()
```

Routing promptunu oluşturur.

---

```python
_build_response_prompt()
```

Tool çalıştıktan sonraki promptu oluşturur.

---

```python
_build_routing_prompt()

_build_response_prompt()

_parse_response()

_validate_response()
```

LLM Service ile iletişim kurar.

---

```python
_parse_response()
```

LLM çıktısını `BrainResponse` nesnesine dönüştürür.

LLM cevabı JSON'u Markdown kod bloğu (örneğin ` ```json `) içinde döndürürse, JSON parse işleminden önce yalnızca dış kod bloğu işaretlerini temizler. İçerik daha sonra mevcut JSON ve `BrainResponse` validasyonundan geçer. Kod bloğu olmayan cevaplar değiştirilmez.

---

```python
_validate_response()
```

LLM çıktısının framework kontratına uygun olup olmadığını doğrular.

---

## 8. Girdi Formatı

```python
Context
```

Brain yalnızca Context okur.

Context üzerinde değişiklik yapmaz.

---

## 9. Çıktı Formatı

```python
BrainResponse
```

Brain her zaman BrainResponse döndürür.

Başka herhangi bir tip döndürmez.

---

## 10. Yaşam Döngüsü

1. Orchestrator Brain'i çağırır.
2. Brain Context'i analiz eder.
3. Context içerisinde `tool_result` alanı kontrol edilir.
4. Routing Mode veya Response Mode seçilir.
5. İlgili prompt oluşturulur.
6. LLM çağrılır.
7. LLM çıktısı doğrulanır.
8. BrainResponse oluşturulur.
9. Orchestrator'a döndürülür.

---

## 11. Bağımlılıklar

Brain aşağıdaki bileşenleri bilir;

- Context
- BrainResponse
- Registry
- LLM Service
- brain_prompt.py

Başka hiçbir framework bileşenini bilmez.

---

## 12. Bilmediği Bileşenler

Brain;

- Tool çalıştırmaz.
- API katmanını bilmez.
- FastAPI bilmez.
- PDF Loader bilmez.
- Vector Store bilmez.
- Orchestrator'ın iç mantığını bilmez.

---

## 13. Sorumlulukları

- Context'i analiz etmek.
- Tool gerekip gerekmediğine karar vermek.
- Tool listesini prompt içerisine yerleştirmek.
- LLM'i çağırmak.
- LLM çıktısını doğrulamak.
- BrainResponse üretmek.
- Tool sonucunu kullanıcıya gönderilecek nihai cevaba dönüştürmek.

---

## 14. Sorumlu Olmadığı İşler

Brain;

- Tool çalıştırmaz.
- Registry yönetmez.
- Context oluşturmaz.
- Context güncellemez.
- ToolResult üretmez.
- API cevabı döndürmez.

---

## 15. Tasarım Kararları

- Brain stateless olacaktır.
- Brain yalnızca tek public metoda sahip olacaktır (`think()`).
- Brain Tool'ları doğrudan çağırmayacaktır.
- Brain yalnızca Registry üzerinden Tool bilgilerine erişecektir.
- Brain yalnızca LLM Service üzerinden model çağıracaktır.
- Brain yalnızca BrainResponse döndürecektir.
- Aynı request içerisinde Brain birden fazla kez çalıştırılabilir.

---

## 16. Alternatif Tasarımlar

### Brain'in farklı tiplerde veri döndürmesi

**Reddedildi.**

Sebep;

Brain her zaman BrainResponse döndürmelidir.

Framework içerisinde tek bir karar modeli kullanılması mimariyi daha sade ve sürdürülebilir hale getirir.

### Brain'in Tool çalıştırması

**Reddedildi.**

Sebep;

Karar verme ve iş yapma sorumlulukları birbirine karışır.

---

### Orchestrator'ın Prompt oluşturması

**Reddedildi.**

Sebep;

Prompt, Brain'in düşünme mekanizmasının bir parçasıdır.

---

### Tool'un kullanıcı cevabını üretmesi

**Reddedildi.**

Sebep;

Tool yalnızca kendi görevini yerine getirmelidir.

Kullanıcı ile iletişim kuran tek bileşen Brain olmalıdır.

---

### Brain'in doğrudan Gemini/OpenAI API kullanması

**Reddedildi.**

Sebep;

Brain belirli bir modele bağımlı hale gelir.

LLM Service katmanı sayesinde model bağımsızlığı korunur.

---

## 17. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Retry mekanizması
- Structured Output doğrulaması
- Confidence Score
- Multi-step Reasoning
- Planning

gibi özellikler Brain'e eklenebilir.

Bu özellikler mevcut mimariyi değiştirmeden eklenebilecek şekilde tasarlanmıştır.

---

## 18. Implementasyon Notları

- Brain, uygulama boyunca tek bir instance olarak kullanılacaktır.
- Prompt üretimi `prompts/brain_prompt.py` üzerinden yapılacaktır.
- Brain, LLM'den JSON formatında çıktı bekleyecektir.
- Geçersiz LLM çıktıları exception olarak ele alınacaktır.
- Tool çalıştırma işlemi hiçbir zaman Brain içerisinde yapılmayacaktır.
- Tool sonucunun kullanıcıya sunulacak son halini oluşturmak yine Brain'in sorumluluğudur.
- İlk Brain çağrısı Routing Mode'da çalışacaktır.
- Tool çalıştırıldıktan sonra aynı Brain ikinci kez Response Mode'da çalıştırılacaktır.
- Response Mode sonunda her zaman `DIRECT_RESPONSE` kararı üretilecektir.

# ============================================================================

# 14. AGENT RESPONSE SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                      |
| ------------ | -------------------------- |
| Katman       | Models                     |
| Dosya        | `models/agent_response.py` |
| Public Class | `AgentResponse`            |
| Oluşturan    | Orchestrator               |
| Okuyan       | API                        |
| Yaşam Süresi | Tek Request                |
| İş Mantığı   | İçermez                    |

---

## 1. Amacı

`AgentResponse`, framework tarafından kullanıcıya gönderilecek nihai cevabı temsil eden veri modelidir.

Framework içerisinde kullanılan iç modeller (`Context`, `BrainResponse`, `ToolResult`) dış dünyaya açılmaz.

API katmanı yalnızca `AgentResponse` kullanır.

---

## 2. Veri Yapısı

```python
class AgentResponse(BaseModel):

    response: str
```

---

## 3. Alan Açıklamaları

### response

Kullanıcıya gönderilecek nihai doğal dil cevabıdır.

Bu alan Orchestrator tarafından oluşturulur.

Örnek;

```text
"PDF'nin özeti aşağıdaki gibidir..."
```

---

## 4. Girdi Formatı

Orchestrator tarafından oluşturulur.

Örnek;

```python
AgentResponse(
    response="Merhaba! Size nasıl yardımcı olabilirim?"
)
```

---

## 5. Çıktı Formatı

API katmanı bu modeli doğrudan kullanıcıya döndürür.

---

## 6. Public API

```python
class AgentResponse(BaseModel)
```

Public metod içermez.

Yalnızca veri modeli olarak kullanılır.

---

## 7. Yaşam Döngüsü

1. Orchestrator iş akışını tamamlar.
2. Nihai kullanıcı cevabını oluşturur.
3. AgentResponse nesnesi oluşturulur.
4. API katmanına döndürülür.
5. Kullanıcıya iletilir.

---

## 8. Sorumlulukları

- Nihai kullanıcı cevabını temsil etmek.
- Framework ile API arasındaki veri modeli olmak.
- API'ye standart bir dönüş tipi sağlamak.

---

## 9. Sorumlu Olmadığı İşler

AgentResponse;

- Karar vermez.
- Tool çalıştırmaz.
- Prompt oluşturmaz.
- LLM çağırmaz.
- Context taşımaz.

---

## 10. Tasarım Kararları

- AgentResponse yalnızca API katmanında kullanılacaktır.
- Framework içerisindeki diğer modeller dış dünyaya açılmayacaktır.
- İlk sürümde yalnızca `response` alanı bulunacaktır.
- Yeni alanlar yalnızca gerçek ihtiyaç oluştuğunda eklenecektir (YAGNI).

---

## 11. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda aşağıdaki alanlar eklenebilir.

- used_tool
- execution_time
- sources
- metadata

Mevcut mimari bu alanların eklenmesine uygundur.

---

## 12. Implementasyon Notları

- `AgentResponse`, Pydantic `BaseModel` kullanılarak geliştirilecektir.
- Public metod içermeyecektir.
- Framework'ün dış dünyaya açılan tek response modeli olacaktır.

# ============================================================================

# 15. ORCHESTRATOR SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                   |
| ------------ | ----------------------- |
| Katman       | Agent                   |
| Dosya        | `agent/orchestrator.py` |
| Public Class | `Orchestrator`          |
| Oluşturan    | `main.py`               |
| Okuyan       | API                     |
| Yaşam Süresi | Uygulama Süresi Boyunca |
| İş Mantığı   | İçerir                  |

---

## 1. Amacı

`Orchestrator`, framework içerisindeki iş akışını yöneten merkezi bileşendir.

Görevi, kullanıcı isteğini uygun sırayla ilgili bileşenlere yönlendirmek ve tüm süreci koordine etmektir.

Orchestrator herhangi bir karar vermez.

Herhangi bir Tool'un iş mantığını içermez.

Yalnızca bileşenlerin doğru sırada çalışmasını sağlar.

---

## 2. Neden Var?

Framework içerisinde;

- Brain'in ne zaman çalıştırılacağı,
- Tool'un ne zaman çağrılacağı,
- Context'in ne zaman güncelleneceği,
- Nihai cevabın ne zaman oluşturulacağı

gibi işlemlerin tek bir merkezden yönetilmesi gerekir.

Bu sorumluluk Orchestrator'a aittir.

Bu sayede framework içerisindeki her bileşen yalnızca kendi görevinden sorumlu olur ve bileşenler arasındaki bağımlılık minimum seviyede tutulur.

## 3. Sistemdeki Konumu

```text
                HTTP Request
                     │
                     ▼
                    API
                     │
                     ▼
                 Context
                     │
                     ▼
               Orchestrator
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
       Brain               AgentResponse
          │
          ▼
    BrainResponse
          │
     USE_TOOL ?
      │       │
      │       └──────────────► DIRECT_RESPONSE / ASK_USER
      │                               │
      ▼                               ▼
   Registry                    AgentResponse
      │
      ▼
     Tool
      │
      ▼
 ToolResult
      │
      ▼
Context.tool_result
      │
      ▼
     Brain
      │
      ▼
BrainResponse
(DIRECT_RESPONSE)
      │
      ▼
AgentResponse
```

Orchestrator, framework içerisindeki bütün bileşenleri birbirine bağlayan merkezi koordinasyon katmanıdır.

Hiçbir karar vermez.

Hiçbir Tool'un iş mantığını içermez.

Yalnızca bileşenlerin doğru sırayla çalışmasını sağlar.

## 4. Public API

```python
async def run(
    context: Context
) -> AgentResponse
```

Orchestrator'ın dış dünyaya açtığı tek public metot `run()` metodudur.

Framework içerisindeki bütün iş akışı bu metot üzerinden başlatılır.

Her kullanıcı isteği için Orchestrator yalnızca bir kez çağrılır.

Metot tamamlandığında framework tarafından üretilen nihai kullanıcı cevabını temsil eden `AgentResponse` nesnesini döndürür.

---

## 5. Çalışma Algoritması

Orchestrator aşağıdaki sırayla çalışır.

### Adım 1

Brain çalıştırılır.

```python
brain_response = await brain.think(context)
```

---

### Adım 2

BrainResponse içerisindeki `decision` alanı kontrol edilir.

Üç farklı senaryo oluşabilir.

- DIRECT_RESPONSE
- ASK_USER
- USE_TOOL

---

### Adım 3A

Karar `DIRECT_RESPONSE` ise herhangi bir Tool çalıştırılmaz.

Brain tarafından üretilen cevap doğrudan `AgentResponse` içerisine yerleştirilir.

```python
return AgentResponse(...)
```

ile iş akışı sonlandırılır.

---

### Adım 3B

Karar `ASK_USER` ise herhangi bir Tool çalıştırılmaz.

Brain tarafından oluşturulan soru doğrudan kullanıcıya gönderilir.

```python
return AgentResponse(...)
```

ile iş akışı sonlandırılır.

---

### Adım 3C

Karar `USE_TOOL` ise Registry kullanılarak ilgili Tool bulunur.

```python
tool = registry.get(...)
```

---

### Adım 4

Bulunan Tool çalıştırılır.

```python
tool_result = await tool.execute(context)
```

---

### Adım 5

Tool sonucu Context içerisine kaydedilir.

```python
context.tool_result = tool_result
```

Bu işlem yalnızca Orchestrator tarafından gerçekleştirilir.

---

### Adım 6

Güncellenmiş Context ile Brain ikinci kez çalıştırılır.

```python
final_response = await brain.think(context)
```

Bu aşamada Brain Response Mode'da çalışır.

---

### Adım 7

Brain tarafından oluşturulan nihai cevap `AgentResponse` nesnesine dönüştürülür.

```python
return AgentResponse(...)
```

ile iş akışı tamamlanır.

## 6. Bağımlılıklar

Orchestrator aşağıdaki bileşenleri bilir;

- Context
- Brain
- Registry
- BrainResponse
- AgentResponse

Başka hiçbir framework bileşenini doğrudan bilmez.

Orchestrator;

- LLM Service kullanmaz.
- PDF Loader kullanmaz.
- Embedding Service kullanmaz.
- Vector Store kullanmaz.
- Tool implementasyonlarını bilmez.

Bu bileşenlerle yalnızca ilgili katmanlar iletişim kurar.

---

## 7. Bilmediği Bileşenler

Orchestrator;

- Gemini / OpenAI gibi LLM sağlayıcılarını bilmez.
- Retrieval sürecini bilmez.
- PDF işleme mantığını bilmez.
- Embedding oluşturmaz.
- Vector Store sorgulamaz.
- Prompt oluşturmaz.
- Tool içerisinde gerçekleştirilen iş mantığını bilmez.

Bu sorumluluklar ilgili bileşenlere aittir.

---

## 8. Sorumlulukları

- İş akışını başlatmak.
- Brain'i doğru zamanda çalıştırmak.
- BrainResponse'u değerlendirmek.
- Registry üzerinden ilgili Tool'u almak.
- Tool'u çalıştırmak.
- Context'i güncellemek.
- Gerekirse Brain'i ikinci kez çalıştırmak.
- Nihai AgentResponse'u oluşturmak.

---

## 9. Sorumlu Olmadığı İşler

Orchestrator;

- Karar vermez.
- Prompt oluşturmaz.
- LLM çağırmaz.
- Retrieval yapmaz.
- Embedding oluşturmaz.
- PDF işlemez.
- Tool iş mantığını içermez.
- Context oluşturmaz.

---

## 10. Tasarım Kararları

- Orchestrator stateless olacaktır.
- Framework içerisinde tek bir Orchestrator instance'ı bulunacaktır.
- Her request için yalnızca bir kez `run()` metodu çağrılacaktır.
- İlk sürümde yalnızca tek bir Tool çalıştırılması desteklenecektir.
- Tool seçim kararı yalnızca Brain tarafından verilecektir.
- Context yalnızca Orchestrator tarafından güncellenecektir.
- Orchestrator yalnızca AgentResponse döndürecektir.

---

## 11. Alternatif Tasarımlar

### Brain'in Tool çalıştırması

**Reddedildi.**

Sebep;

Karar verme ve iş yürütme sorumlulukları birbirinden ayrılmalıdır.

---

### Tool'un doğrudan kullanıcı cevabı üretmesi

**Reddedildi.**

Sebep;

Kullanıcıya gönderilecek tüm cevapların tek bir merkezden (Brain) oluşturulması framework içerisinde tutarlı bir davranış sağlar.

---

### Çok adımlı (Loop) Orchestrator

**Şimdilik tercih edilmedi.**

Sebep;

İlk sürüm tek Tool kullanan iş akışını hedeflemektedir.

Multi-step Agent desteği ilerleyen sürümlerde mevcut mimari genişletilerek eklenebilir.

---

## 12. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda;

- Multi-step Tool Execution
- Planning
- Retry Mechanism
- Parallel Tool Execution
- Multi-Agent Workflow

gibi özellikler eklenebilir.

Mevcut mimari bu genişletmelere uygundur.

---

## 13. Implementasyon Notları

- Orchestrator, uygulama boyunca tek bir instance olarak kullanılacaktır.
- Tool seçiminde yalnızca Registry kullanılacaktır.
- Tool nesneleri Registry tarafından yönetilecektir.
- Orchestrator Tool oluşturmayacak, yalnızca Registry'den alacaktır.
- Context güncellemeleri yalnızca Orchestrator tarafından yapılacaktır.
- İlk sürümde en fazla bir Tool çalıştırılacaktır.
- Framework'ün bütün iş akışı `run()` metodu üzerinden yönetilecektir.

# ============================================================================

# 16. MEMORY MANAGER SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                     |
| ------------ | ------------------------- |
| Katman       | Agent                     |
| Dosya        | `agent/memory_manager.py` |
| Public Class | `MemoryManager`           |
| Oluşturan    | `main.py`                 |
| Okuyan       | `Orchestrator`            |
| Yaşam Süresi | Uygulama Süresi Boyunca   |
| İş Mantığı   | İçerir                    |

---

## 1. Amacı

`MemoryManager`, framework içerisinde uzun süreli hafızanın yönetilmesinden sorumludur.

Görevi, gerekli durumlarda hafızayı yüklemek ve güncellenen hafızayı kalıcı olarak saklamaktır.

MemoryManager karar vermez.

Tool çalıştırmaz.

Yalnızca hafızanın okunması ve yazılması işlemlerini yönetir.

---

## 2. Neden Var?

Framework büyüdükçe kullanıcıyla yapılan konuşmaların ve önemli bilgilerin korunması gerekecektir.

Bu sorumluluğun Brain veya Orchestrator içerisinde bulunması katmanlar arasındaki sorumluluk ayrımını bozar.

Bu nedenle hafıza işlemleri tek bir bileşen altında toplanmıştır.

---

## 3. Sistemdeki Konumu

```text
                Orchestrator
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
 MemoryManager              Brain
          │
          ▼
   Memory Storage
```

MemoryManager yalnızca hafıza işlemlerinden sorumludur.

Framework içerisindeki diğer bileşenler hafızaya doğrudan erişmez.

---

## 4. Public API

```python
load(...)
```

İlgili hafızayı yükler.

---

```python
save(...)
```

Güncellenen hafızayı kalıcı olarak kaydeder.

---

İlk sürümde yalnızca bu iki public metot bulunacaktır.

---

## 5. Çalışma Algoritması

### Hafıza Okuma

1. Orchestrator MemoryManager'ı çağırır.
2. İlgili hafıza yüklenir.
3. Hafıza Orchestrator'a döndürülür.

---

### Hafıza Yazma

1. Framework iş akışı tamamlanır.
2. Güncellenen bilgiler MemoryManager'a gönderilir.
3. MemoryManager hafızayı kaydeder.

---

## 6. Bağımlılıklar

MemoryManager aşağıdaki bileşenleri bilir;

- Memory Storage

Başka hiçbir framework bileşenini bilmez.

---

## 7. Bilmediği Bileşenler

MemoryManager;

- Brain
- Registry
- Tool
- LLM Service
- Prompt
- API

bileşenlerini bilmez.

---

## 8. Sorumlulukları

- Hafızayı yüklemek.
- Hafızayı kaydetmek.
- Hafıza erişimini tek merkezden yönetmek.

---

## 9. Sorumlu Olmadığı İşler

MemoryManager;

- Karar vermez.
- Context oluşturmaz.
- Context güncellemez.
- Prompt oluşturmaz.
- Tool çalıştırmaz.
- LLM çağırmaz.

---

## 10. Tasarım Kararları

- MemoryManager stateless olacaktır.
- Framework içerisinde tek bir MemoryManager instance'ı bulunacaktır.
- Context güncellemesi MemoryManager tarafından yapılmayacaktır.
- Hafıza yönetimi yalnızca Orchestrator üzerinden gerçekleştirilecektir.

---

## 11. Alternatif Tasarımlar

### Brain'in hafızayı yönetmesi

**Reddedildi.**

Sebep;

Brain'in sorumluluğu karar vermektir.

---

### Tool'ların hafızaya erişmesi

**Reddedildi.**

Sebep;

Hafıza erişimi merkezi olarak yönetilmelidir.

---

### Context'in doğrudan hafıza yönetmesi

**Reddedildi.**

Sebep;

Context yalnızca veri taşıyan bir modeldir.

---

## 12. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Conversation Memory
- Vector Memory
- Summary Memory
- Redis
- SQLite
- PostgreSQL

gibi farklı hafıza sistemleri eklenebilir.

Mevcut mimari bu genişletmelere uygundur.

---

## 13. Implementasyon Notları

- İlk sürümde basit bir implementasyon kullanılacaktır.
- Hafıza erişimi yalnızca MemoryManager üzerinden yapılacaktır.
- MemoryManager, Context üzerinde doğrudan değişiklik yapmayacaktır.
- Hafızanın Context'e eklenmesi yalnızca Orchestrator tarafından gerçekleştirilecektir.

Memory desteği framework'ün ikinci sürümünde eklenecektir.

İlk sürüm stateless çalışacaktır.

# ============================================================================

# 17. LLM SERVICE SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                   |
| ------------ | ----------------------- |
| Katman       | Services                |
| Dosya        | `services/llm.py`       |
| Public Class | `LLMService`            |
| Oluşturan    | `main.py`               |
| Okuyan       | `Brain`                 |
| Yaşam Süresi | Uygulama Süresi Boyunca |
| İş Mantığı   | İçerir                  |

---

## 1. Amacı

`LLMService`, framework ile Büyük Dil Modeli (LLM) arasındaki iletişimi yöneten servis katmanıdır.

Framework içerisindeki hiçbir bileşen doğrudan Gemini API'si ile iletişim kurmaz.

Tüm model çağrıları yalnızca `LLMService` üzerinden gerçekleştirilir.

---

## 2. Neden Var?

Brain'in görevi karar vermektir.

Model sağlayıcısıyla iletişim kurmak değildir.

LLM çağrılarının ayrı bir servis altında toplanması;

- Model bağımlılığını azaltır.
- Kod tekrarını önler.
- Test edilebilirliği artırır.
- İleride farklı modellere geçişi kolaylaştırır.

---

## 3. Sistemdeki Konumu

```text
Brain
    │
    ▼
LLM Service
    │
    ▼
Gemini API
```

LLM Service yalnızca model ile iletişim kurar.

Framework mantığını bilmez.

---

## 4. Public API

```python
async def generate(
    prompt: str
) -> str
```

LLM Service dış dünyaya yalnızca tek bir public metot açacaktır.

Bu metot;

- Prompt'u modele gönderir.
- Model cevabını alır.
- Ham metni (`str`) olarak geri döndürür.

---

## 5. Girdi Formatı

```python
prompt: str
```

LLM Service yalnızca tek bir string prompt alır.

Prompt'un nasıl oluşturulduğunu bilmez.

Bu sorumluluk Brain'e aittir.

---

## 6. Çıktı Formatı

```python
str
```

Modelden dönen ham metni olduğu gibi döndürür.

Örnek:

```text
{
    "decision": "USE_TOOL",
    "tool_name": "pdf_qa"
}
```

LLM Service bu çıktıyı yorumlamaz.

JSON parse işlemi Brain tarafından gerçekleştirilir.

---

## 7. Yaşam Döngüsü

1. Brain prompt oluşturur.
2. Prompt LLM Service'e gönderilir.
3. LLM Service Gemini API'sini çağırır.
4. Model cevabı alınır.
5. Ham metin Brain'e döndürülür.

---

## 8. Bağımlılıklar

LLM Service aşağıdaki bileşenleri bilir;

- Gemini SDK
- Config / Settings

Başka hiçbir framework bileşenini bilmez.

---

## 9. Bilmediği Bileşenler

LLM Service;

- Brain
- Orchestrator
- Registry
- Tool
- Context
- BrainResponse
- AgentResponse

bileşenlerini tanımaz.

Framework mantığından tamamen bağımsızdır.

---

## 10. Sorumlulukları

- Model ile iletişim kurmak.
- Prompt'u modele göndermek.
- Model cevabını almak.
- Ham metni geri döndürmek.

---

## 11. Sorumlu Olmadığı İşler

LLM Service;

- Karar vermez.
- Prompt oluşturmaz.
- JSON parse etmez.
- BrainResponse üretmez.
- Tool seçmez.
- Tool çalıştırmaz.
- Context oluşturmaz.
- AgentResponse üretmez.

---

## 12. Tasarım Kararları

- LLM Service stateless olacaktır.
- Framework içerisinde tek bir LLM Service instance'ı bulunacaktır.
- İlk sürümde yalnızca Gemini kullanılacaktır.
- LLM Service yalnızca model iletişiminden sorumlu olacaktır.
- Prompt oluşturmayacaktır.
- JSON parse etmeyecektir.
- Framework modellerini bilmeyecektir.

---

## 13. Alternatif Tasarımlar

### Brain'in doğrudan Gemini API'sini çağırması

**Reddedildi.**

Sebep;

Brain belirli bir modele bağımlı hale gelir.

Model değişikliği zorlaşır ve sorumluluk ayrımı bozulur.

---

### BaseLLM Soyutlama Katmanı

**Şimdilik tercih edilmedi.**

Sebep;

İlk sürüm yalnızca tek bir model (Gemini) kullanacaktır.

İkinci bir model desteği oluştuğunda ortak bir soyutlama katmanı eklenebilir.

Şimdilik bu yapı gereksiz karmaşıklık oluşturacaktır (YAGNI).

---

## 14. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- GPT desteği
- Claude desteği
- Model seçimi
- Retry mekanizması
- Streaming Response
- Structured Output
- Function Calling

gibi özellikler eklenebilir.

Mevcut mimari bu genişletmelere uygundur.

---

## 15. Implementasyon Notları

- LLM Service uygulama boyunca tek bir instance olarak kullanılacaktır.
- İlk sürümde yalnızca Gemini kullanılacaktır.
- Tüm model çağrıları `generate()` metodu üzerinden gerçekleştirilecektir.
- LLM Service yalnızca ham metin (`str`) döndürecektir.
- Framework'e ait hiçbir model bu katmanda kullanılmayacaktır.

# ============================================================================

# 18. EMBEDDING SERVICE SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                               |
| ------------ | ----------------------------------- |
| Katman       | Services                            |
| Dosya        | `services/embedding.py`             |
| Public Class | `EmbeddingService`                  |
| Oluşturan    | `main.py`                           |
| Okuyan       | `PDFQATool`, `DocumentAnalysisTool` |
| Yaşam Süresi | Uygulama Süresi Boyunca             |
| İş Mantığı   | İçerir                              |

---

## 1. Amacı

`EmbeddingService`, metinleri embedding vektörlerine dönüştüren servis katmanıdır.

Framework içerisindeki hiçbir Tool embedding modelini doğrudan kullanmaz.

Tüm embedding işlemleri yalnızca `EmbeddingService` üzerinden gerçekleştirilir.

---

## 2. Neden Var?

Embedding oluşturma işlemi Tool'ların sorumluluğu değildir.

Bu işlemin ayrı bir servis altında toplanması;

- Kod tekrarını önler.
- Farklı embedding modellerine geçişi kolaylaştırır.
- Tool'ları sade tutar.

---

## 3. Sistemdeki Konumu

```text
Tool
    │
    ▼
Embedding Service
    │
    ▼
Embedding Model
```

Embedding Service yalnızca embedding üretir.

---

## 4. Public API

```python
embed(
    text: str
) -> list[float]
```

Tek bir metni embedding'e dönüştürür.

---

```python
embed_many(
    texts: list[str]
) -> list[list[float]]
```

Birden fazla metni embedding'e dönüştürür.

---

## 5. Girdi Formatı

Tekli kullanım

```python
text: str
```

Çoklu kullanım

```python
texts: list[str]
```

---

## 6. Çıktı Formatı

Tekli kullanım

```python
list[float]
```

Çoklu kullanım

```python
list[list[float]]
```

---

## 7. Yaşam Döngüsü

1. Tool embedding ister.
2. EmbeddingService çağrılır.
3. Embedding modeli çalıştırılır.
4. Embedding vektörleri Tool'a döndürülür.

---

## 8. Bağımlılıklar

EmbeddingService aşağıdaki bileşenleri bilir;

- Embedding Model
- Config / Settings

Başka hiçbir framework bileşenini bilmez.

---

## 9. Bilmediği Bileşenler

EmbeddingService;

- Brain
- Orchestrator
- Registry
- Context
- ToolResult
- BrainResponse
- AgentResponse

bileşenlerini tanımaz.

---

## 10. Sorumlulukları

- Tek metin embedding'i üretmek.
- Çoklu metin embedding'i üretmek.
- Embedding modeli ile iletişim kurmak.

---

## 11. Sorumlu Olmadığı İşler

EmbeddingService;

- Chunk oluşturmaz.
- Retrieval yapmaz.
- PDF işlemez.
- Karar vermez.
- Tool çalıştırmaz.

---

## 12. Tasarım Kararları

- Stateless olacaktır.
- Tek instance kullanılacaktır.
- İlk sürümde tek embedding modeli kullanılacaktır.
- Tool'lar embedding modelini doğrudan kullanmayacaktır.

---

## 13. Alternatif Tasarımlar

### Tool'un doğrudan embedding modeli kullanması

**Reddedildi.**

Sebep;

Tool ile model bağımlılığı artar ve kod tekrarına neden olur.

---

## 14. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Farklı embedding modelleri
- Batch optimizasyonu
- Cache
- GPU desteği

eklenebilir.

---

## 15. Implementasyon Notları

- Uygulama boyunca tek bir instance kullanılacaktır.
- İlk sürümde tek embedding modeli kullanılacaktır.
- Embedding işlemleri yalnızca bu servis üzerinden yapılacaktır.

# ============================================================================

# 19. VECTOR STORE SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                      |
| ------------ | -------------------------- |
| Katman       | Services                   |
| Dosya        | `services/vector_store.py` |
| Public Class | `VectorStore`              |
| Oluşturan    | `main.py`                  |
| Okuyan       | `PDFQATool`                |
| Yaşam Süresi | Uygulama Süresi Boyunca    |
| İş Mantığı   | İçerir                     |

---

## 1. Amacı

`VectorStore`, embedding vektörlerini saklamak ve benzerlik araması yapmak için kullanılan servis katmanıdır.

Framework içerisindeki hiçbir Tool doğrudan FAISS veya başka bir Vector Database kullanmaz.

Tüm vector işlemleri yalnızca `VectorStore` üzerinden gerçekleştirilir.

---

## 2. Neden Var?

Embedding üretmek ile embedding saklamak farklı sorumluluklardır.

Embedding oluşturma işlemi `EmbeddingService` tarafından gerçekleştirilirken, embedding'lerin indexlenmesi ve benzerlik araması `VectorStore` tarafından gerçekleştirilir.

Bu ayrım;

- Kod tekrarını azaltır.
- Sorumlulukları netleştirir.
- Farklı Vector Database'lere geçişi kolaylaştırır.

---

## 3. Sistemdeki Konumu

```text
Tool
    │
    ▼
Embedding Service
    │
    ▼
Embeddings
    │
    ▼
Vector Store
    │
    ▼
FAISS
```

VectorStore yalnızca embedding vektörlerini yönetir.

Embedding oluşturmaz.

---

## 4. Public API

```python
build(
    embeddings: list[list[float]],
    chunks: list[str]
) -> None
```

Embedding'leri kullanarak index oluşturur.

---

```python
search(
    query_embedding: list[float],
    k: int = 5
) -> list[str]
```

Query embedding'ine en yakın chunk'ları döndürür.

---

## 5. Girdi Formatı

### build()

```python
embeddings: list[list[float]]

chunks: list[str]
```

---

### search()

```python
query_embedding: list[float]

k: int = 5
```

---

## 6. Çıktı Formatı

### build()

```python
None
```

---

### search()

```python
list[str]
```

Benzerliği en yüksek chunk'lar döndürülür.

---

## 7. Veri Akışı

### Index Oluşturma

```text
Chunks
      │
      ▼
Embedding Service
      │
      ▼
Embeddings
      │
      ▼
Vector Store
      │
      ▼
FAISS Index
```

---

### Similarity Search

```text
Query
      │
      ▼
Embedding Service
      │
      ▼
Query Embedding
      │
      ▼
Vector Store
      │
      ▼
Relevant Chunks
```

---

## 8. Yaşam Döngüsü

### Index Oluşturma

1. Tool chunk'ları oluşturur.
2. EmbeddingService embedding'leri üretir.
3. Embedding'ler VectorStore'a gönderilir.
4. FAISS indexi oluşturulur.

---

### Arama

1. Tool query embedding'ini üretir.
2. Query embedding VectorStore'a gönderilir.
3. Similarity Search yapılır.
4. İlgili chunk'lar Tool'a döndürülür.

---

## 9. Bağımlılıklar

VectorStore aşağıdaki bileşenleri bilir;

- FAISS

Başka hiçbir framework bileşenini bilmez.

---

## 10. Bilmediği Bileşenler

VectorStore;

- Brain
- Orchestrator
- Registry
- Context
- LLM Service
- Embedding Service

bileşenlerini bilmez.

Embedding'lerin nasıl üretildiği VectorStore'un sorumluluğunda değildir.

---

## 11. Sorumlulukları

- Embedding vektörlerini indexlemek.
- FAISS indexini yönetmek.
- Similarity Search yapmak.
- İlgili chunk'ları döndürmek.

---

## 12. Sorumlu Olmadığı İşler

VectorStore;

- Embedding üretmez.
- PDF işlemez.
- Chunk oluşturmaz.
- Prompt oluşturmaz.
- LLM çağırmaz.
- Karar vermez.

---

## 13. Tasarım Kararları

- VectorStore, tek bir PDFQA işlemi boyunca stateful olacaktır.
- Her `PDFQATool.execute()` çağrısı kendi VectorStore instance'ını oluşturacaktır.
- VectorStore uygulama genelinde singleton olarak paylaşılmayacaktır.
- İlk sürümde FAISS kullanılacaktır.
- Embedding üretimi tamamen EmbeddingService'e ait olacaktır.
- VectorStore yalnızca embedding vektörleri ile çalışacaktır.

Bu yaşam döngüsü, `build()` ile oluşturulan FAISS indexinin ve chunk eşleşmelerinin yalnızca ilgili PDF isteğine ait kalmasını sağlar.

### Decision Log: Request-Scoped VectorStore

**Karar:** VectorStore, application-level singleton yerine PDFQATool çalışması başına oluşturulacaktır.

**Gerekçe:** `build()` sonrası index ve chunk listesi `search()` için bellekte tutulmalıdır; bu nedenle VectorStore teknik olarak stateful'dur. Uygulama genelinde paylaşılan tek bir instance, eşzamanlı isteklerde indexlerin birbirini ezmesine ve farklı PDF'ler arasında veri karışmasına neden olabilir.

**Reddedilen yaklaşım:** Application-level singleton VectorStore. Bu yaklaşım yalnızca tek istekli bir ortamda güvenlidir ve request izolasyonunu korumaz.

---

## 14. Alternatif Tasarımlar

### VectorStore'un Embedding üretmesi

**Reddedildi.**

Sebep;

Embedding üretmek farklı, embedding saklamak farklı sorumluluklardır.

Bu iki sorumluluğun aynı sınıfta bulunması SRP'yi ihlal eder.

---

### Tool'un doğrudan FAISS kullanması

**Reddedildi.**

Sebep;

Tool ile Vector Database arasında gereksiz bağımlılık oluşur.

Vector Database değiştiğinde bütün Tool'ların değiştirilmesi gerekir.

---

## 15. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- ChromaDB
- Pinecone
- Weaviate
- Milvus
- Hybrid Search
- Metadata Filtering

gibi özellikler eklenebilir.

Mevcut mimari bu genişletmelere uygundur.

---

## 16. Implementasyon Notları

- İlk sürümde FAISS `IndexFlatL2` kullanılacaktır.
- Index oluşturma işlemi `build()` metodu ile gerçekleştirilecektir.
- Similarity Search işlemi `search()` metodu ile gerçekleştirilecektir.
- VectorStore embedding üretmeyecektir.
- Embedding üretimi tamamen EmbeddingService tarafından gerçekleştirilecektir.
- VectorStore, PDFQATool tarafından her execute çağrısında oluşturulacaktır.

# ============================================================================

# 20. PDF LOADER SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                               |
| ------------ | ----------------------------------- |
| Katman       | Services                            |
| Dosya        | `services/pdf_loader.py`            |
| Public Class | `PDFLoader`                         |
| Oluşturan    | `main.py`                           |
| Okuyan       | `PDFQATool`, `DocumentAnalysisTool` |
| Yaşam Süresi | Uygulama Süresi Boyunca             |
| İş Mantığı   | İçerir                              |

---

## 1. Amacı

`PDFLoader`, PDF dosyalarını okunabilir metne dönüştüren servis katmanıdır.

Framework içerisindeki hiçbir Tool doğrudan PDF okuma kütüphanesi kullanmaz.

Tüm PDF okuma işlemleri yalnızca `PDFLoader` üzerinden gerçekleştirilir.

---

## 2. Neden Var?

PDF okuma işlemi Tool'ların sorumluluğu değildir.

Bu işlemin ayrı bir servis altında toplanması;

- Kod tekrarını önler.
- PDF kütüphanesini soyutlar.
- Tool'ları sade tutar.
- İleride farklı PDF kütüphanelerine geçişi kolaylaştırır.

---

## 3. Sistemdeki Konumu

```text
Tool
    │
    ▼
PDF Loader
    │
    ▼
PDF Library
```

PDFLoader yalnızca PDF dosyasını okur.

Chunk oluşturmaz.

---

## 4. Public API

```python
load(
    pdf_path: str
) -> str
```

PDF dosyasını okur.

Temel metin temizliği uygular.

Temizlenmiş ham metni döndürür.

---

## 5. Girdi Formatı

```python
pdf_path: str
```

Okunacak PDF dosyasının yoludur.

---

## 6. Çıktı Formatı

```python
str
```

PDF içerisinden çıkarılan temizlenmiş ham metin döndürülür.

Örnek;

```text
This paper introduces Retrieval Augmented Generation...
```

---

## 7. Veri Akışı

```text
PDF File
      │
      ▼
PDF Loader
      │
      ▼
Raw Text
      │
      ▼
Basic Cleaning
      │
      ▼
Clean Text
```

PDFLoader yalnızca okunabilir metin üretir.

---

## 8. Yaşam Döngüsü

1. Tool PDFLoader'ı çağırır.
2. PDF dosyası okunur.
3. Temel metin temizliği uygulanır.
4. Temizlenmiş metin Tool'a döndürülür.

---

## 9. Bağımlılıklar

PDFLoader aşağıdaki bileşenleri bilir;

- PDF Library
- Config / Settings

Başka hiçbir framework bileşenini bilmez.

---

## 10. Bilmediği Bileşenler

PDFLoader;

- Brain
- Orchestrator
- Registry
- Context
- LLM Service
- Embedding Service
- Vector Store

bileşenlerini tanımaz.

---

## 11. Sorumlulukları

- PDF dosyasını okumak.
- Metni çıkarmak.
- Temel metin temizliği uygulamak.
- Temizlenmiş metni döndürmek.

---

## 12. Sorumlu Olmadığı İşler

PDFLoader;

- Chunk oluşturmaz.
- Embedding üretmez.
- Similarity Search yapmaz.
- LLM çağırmaz.
- Prompt oluşturmaz.
- Karar vermez.

---

## 13. Tasarım Kararları

- PDFLoader stateless olacaktır.
- Framework içerisinde tek bir PDFLoader instance'ı bulunacaktır.
- İlk sürümde tek bir PDF kütüphanesi kullanılacaktır.
- PDFLoader yalnızca metin çıkaracaktır.
- Chunk oluşturma işlemi Tool tarafından gerçekleştirilecektir.
- Yalnızca temel metin temizliği uygulanacaktır.

---

## 14. Alternatif Tasarımlar

### PDFLoader'ın Chunk oluşturması

**Reddedildi.**

Sebep;

PDF okuma ile metin parçalama farklı sorumluluklardır.

Chunk oluşturma Tool'un iş akışının bir parçasıdır.

---

### Tool'un doğrudan PDF Library kullanması

**Reddedildi.**

Sebep;

Tool ile PDF kütüphanesi arasında gereksiz bağımlılık oluşur.

PDF kütüphanesi değiştiğinde bütün Tool'ların değiştirilmesi gerekir.

---

## 15. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- DOCX desteği
- TXT desteği
- OCR desteği
- Sayfa bazlı okuma
- Metadata çıkarımı
- Çoklu dosya desteği

gibi özellikler eklenebilir.

Mevcut mimari bu genişletmelere uygundur.

---

## 16. Implementasyon Notları

- İlk sürümde `pypdf` kullanılacaktır.
- PDFLoader yalnızca temizlenmiş ham metin döndürecektir.
- Temel metin temizliği gerçekleştirilecektir.
- Chunk oluşturma işlemi bu servis içerisinde yapılmayacaktır.
- PDF okuma işlemleri yalnızca bu servis üzerinden gerçekleştirilecektir.

# ============================================================================

# 21. PDF QA TOOL SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                   |
| ------------ | ----------------------- |
| Katman       | Tools                   |
| Dosya        | `tools/pdf_qa.py`       |
| Public Class | `PDFQATool`             |
| Kalıtım      | `BaseTool`              |
| Oluşturan    | `main.py`               |
| Okuyan       | `Registry`              |
| Yaşam Süresi | Uygulama Süresi Boyunca |
| İş Mantığı   | İçerir                  |

---

## 1. Amacı

`PDFQATool`, kullanıcının yüklediği PDF dosyası hakkında soru cevaplamak için kullanılan Tool'dur.

Tool;

- PDF dosyasını okur,
- Metni parçalara ayırır,
- Embedding oluşturur,
- Similarity Search gerçekleştirir,
- LLM kullanarak cevabı üretir.

Sonuç olarak bir `ToolResult` döndürür.

---

## 2. Neden Var?

PDF tabanlı soru cevaplama işlemi framework içerisinde tek başına bir iş akışıdır.

Bu iş akışının Brain veya Orchestrator içerisinde bulunması sorumlulukların karışmasına neden olur.

Bu nedenle PDF QA süreci ayrı bir Tool olarak tasarlanmıştır.

---

## 3. Sistemdeki Konumu

```text
Context
    │
    ▼
PDFQATool
    │
    ▼
PDFLoader
    │
    ▼
_split_text()
    │
    ▼
EmbeddingService
    │
    ▼
VectorStore
    │
    ▼
LLMService
    │
    ▼
ToolResult
```

PDFQATool yalnızca PDF tabanlı soru cevaplama sürecini yönetir.

---

## 4. Public API

```python
async def execute(
    context: Context
) -> ToolResult
```

Framework tarafından çağrılan tek public metottur.

---

## 5. Private Metotlar

```python
_split_text()
```

Ham metni küçük parçalara (chunks) ayırır.

---

```python
_build_prompt()
```

LLM'e gönderilecek RAG promptunu oluşturur.

---

## 6. Çalışma Algoritması

### Adım 1

Context içerisinden PDF yolu alınır.

```python
context.pdf_path
```

---

### Adım 2

PDFLoader kullanılarak PDF okunur.

```python
text = pdf_loader.load(...)
```

---

### Adım 3

Metin küçük parçalara ayrılır.

```python
chunks = self._split_text(text)
```

---

### Adım 4

Her chunk için embedding üretilir.

```python
embeddings = embedding.embed_many(chunks)
```

---

### Adım 5

Embedding'ler VectorStore içerisine indexlenir.

```python
vector_store.build(
    embeddings,
    chunks
)
```

---

### Adım 6

Kullanıcının sorusu embedding'e dönüştürülür.

```python
query_embedding = embedding.embed(
    context.user_input
)
```

---

### Adım 7

En alakalı chunk'lar bulunur.

```python
relevant_chunks = vector_store.search(
    query_embedding
)
```

---

### Adım 8

RAG promptu oluşturulur.

```python
prompt = self._build_prompt(...)
```

---

### Adım 9

LLM çağrılır.

```python
answer = await llm.generate(prompt)
```

---

### Adım 10

ToolResult oluşturulur.

```python
return ToolResult(

    success=True,

    output=answer
)
```

---

## 7. Girdi Formatı

```python
Context
```

Kullanılan alanlar;

```python
context.user_input

context.pdf_path
```

---

## 8. Çıktı Formatı

```python
ToolResult
```

---

## 9. Yaşam Döngüsü

1. Brain Tool'u seçer.
2. Orchestrator Tool'u çalıştırır.
3. PDF okunur.
4. Chunk oluşturulur.
5. Embedding üretilir.
6. Vector index oluşturulur.
7. Similarity Search yapılır.
8. LLM cevap üretir.
9. ToolResult döndürülür.

---

## 10. Bağımlılıklar

PDFQATool aşağıdaki bileşenleri bilir;

- PDFLoader
- EmbeddingService
- LLMService
- Settings
- Context
- ToolResult

VectorStore, PDFQATool'un constructor dependency'si değildir. Her `execute()` çağrısı kendi request-scoped VectorStore instance'ını oluşturur.

---

## 11. Bilmediği Bileşenler

PDFQATool;

- Brain
- Registry
- Orchestrator
- API

katmanlarını bilmez.

---

## 12. Sorumlulukları

- PDF dosyasını okumak.
- Metni chunk'lara ayırmak.
- Embedding oluşturma sürecini yönetmek.
- Similarity Search yapmak.
- RAG promptu oluşturmak.
- LLM'den cevap almak.
- ToolResult üretmek.

---

## 13. Sorumlu Olmadığı İşler

PDFQATool;

- Tool seçmez.
- Prompt routing yapmaz.
- BrainResponse üretmez.
- Context oluşturmaz.
- Context güncellemez.

---

## 14. Tasarım Kararları

- PDFQATool, `BaseTool` sınıfından kalıtım alacaktır.
- Chunk oluşturma işlemi Tool içerisinde gerçekleştirilecektir.
- PDFLoader yalnızca PDF okuyacaktır.
- Embedding üretimi yalnızca EmbeddingService tarafından yapılacaktır.
- Similarity Search yalnızca VectorStore tarafından gerçekleştirilecektir.
- Nihai cevap yalnızca LLM tarafından üretilecektir.
- `chunk_size`, `chunk_overlap` ve `top_k` değerleri Settings üzerinden alınacaktır.
- VectorStore her execute çağrısında oluşturulacak ve yalnızca o PDFQA işlemi süresince kullanılacaktır.

---

## 15. Alternatif Tasarımlar

### PDFLoader'ın Chunk oluşturması

**Reddedildi.**

Sebep;

PDF okuma ve metin parçalama farklı sorumluluklardır.

---

### VectorStore'un Embedding üretmesi

**Reddedildi.**

Sebep;

VectorStore yalnızca embedding yönetiminden sorumludur.

---

### Tool'un doğrudan FAISS veya PDF kütüphanesi kullanması

**Reddedildi.**

Sebep;

Tool'un servis implementasyonlarına bağımlı olması katmanlar arası bağımlılığı artırır.

---

## 16. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Hybrid Search
- Reranking
- Metadata Filtering
- Citation Support
- Cached Vector Index
- Multi-PDF Search

gibi özellikler eklenebilir.

---

## 17. Implementasyon Notları

- İlk sürümde her istek için yeniden embedding oluşturulacaktır.
- İlk sürümde her istek için yeniden FAISS indexi oluşturulacaktır.
- Chunk oluşturma işlemi `_split_text()` private metodu ile gerçekleştirilecektir.
- RAG promptu `_build_prompt()` private metodu içerisinde oluşturulacaktır.
- Tool her zaman `ToolResult` döndürecektir.

# ============================================================================

# 22. DOCUMENT ANALYSIS TOOL SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                        |
| ------------ | ---------------------------- |
| Katman       | Tools                        |
| Dosya        | `tools/document_analysis.py` |
| Public Class | `DocumentAnalysisTool`       |
| Kalıtım      | `BaseTool`                   |
| Oluşturan    | `main.py`                    |
| Okuyan       | `Registry`                   |
| Yaşam Süresi | Uygulama Süresi Boyunca      |
| İş Mantığı   | İçerir                       |

---

## 1. Amacı

`DocumentAnalysisTool`, kullanıcının yüklediği PDF dokümanını genel olarak analiz etmek için kullanılan Tool'dur.

Tool;

- PDF dosyasını okur.
- Metni parçalara ayırır.
- Her metin parçasını LLM ile analiz eder.
- Ara analizleri birleştirir.
- Final LLM çağrısı ile tek bir analiz sonucu oluşturur.

Sonuç olarak bir `ToolResult` döndürür.

---

## 2. Neden Var?

PDF hakkında genel analiz yapmak, PDF içerisinden belirli bilgileri retrieval ile bulmaktan farklı bir işlemdir.

`PDFQATool`, belirli bir kullanıcı sorusuna cevap vermek için ilgili chunk'ları bulur.

`DocumentAnalysisTool` ise dokümanın tamamını veya büyük bir bölümünü analiz eder.

Bu nedenle iki farklı kullanım senaryosu ayrı Tool'lar olarak tasarlanmıştır.

---

## 3. Sistemdeki Konumu

```text
Context
    │
    ▼
DocumentAnalysisTool
    │
    ▼
PDFLoader
    │
    ▼
Text
    │
    ▼
_split_text()
    │
    ▼
LLMService
    │
    ▼
Chunk Analyses
    │
    ▼
Final LLM Call
    │
    ▼
ToolResult
```

DocumentAnalysisTool kendi analiz iş akışını yönetir.

EmbeddingService ve VectorStore kullanılmaz.

---

## 4. Public API

```python
async def execute(
    context: Context
) -> ToolResult
```

Framework tarafından çağrılan tek public metottur.

---

## 5. Private Metotlar

```python
_split_text()
```

PDF'den çıkarılan metni belirlenen chunk boyutlarına ayırır.

---

```python
_analyze_chunks()
```

Chunk'ları LLM'e göndererek her chunk için ara analiz üretir.

---

```python
_build_final_prompt()
```

Ara analizleri kullanarak final LLM çağrısında kullanılacak promptu oluşturur.

---

## 6. Çalışma Algoritması

### Adım 1

Context içerisinden PDF yolu alınır.

```python
context.pdf_path
```

---

### Adım 2

PDFLoader kullanılarak PDF okunur.

```python
text = pdf_loader.load(...)
```

---

### Adım 3

Metin chunk'lara ayrılır.

Chunking işlemi sayfa sayısına göre değil, metin uzunluğuna göre gerçekleştirilir.

İlk sürümde;

```python
CHUNK_SIZE = 8000
CHUNK_OVERLAP = 500
```

değerleri kullanılacaktır.

---

### Adım 4

Her chunk ayrı bir LLM çağrısı ile analiz edilir.

```text
Chunk 1 → LLM → Analysis 1
Chunk 2 → LLM → Analysis 2
Chunk 3 → LLM → Analysis 3
...
```

Her chunk için bir ara analiz üretilir.

---

### Adım 5

Ara analizler bir araya getirilir.

```text
Analysis 1
Analysis 2
Analysis 3
...
```

---

### Adım 6

Ara analizlerden final cevap üretmek için tek bir LLM çağrısı yapılır.

```python
final_answer = await llm.generate(...)
```

Final LLM çağrısı kullanıcı isteğini ve ara analizleri dikkate alarak nihai doküman analizini oluşturur.

---

### Adım 7

ToolResult oluşturulur.

```python
return ToolResult(
    success=True,
    output=final_answer
)
```

---

## 7. Girdi Formatı

```python
Context
```

Kullanılan alanlar;

```python
context.user_input

context.pdf_path
```

`user_input`, kullanıcının analiz talebini belirtir.

Örneğin;

```text
"Bu PDF'yi 10 maddede özetle."
```

---

## 8. Çıktı Formatı

```python
ToolResult
```

Başarılı durumda;

```python
ToolResult(
    success=True,
    output="..."
)
```

Başarısız durumda;

```python
ToolResult(
    success=False,
    error="..."
)
```

---

## 9. Yaşam Döngüsü

1. Brain Tool'u seçer.
2. Orchestrator Tool'u çalıştırır.
3. PDF okunur.
4. Metin chunk'lara ayrılır.
5. Her chunk LLM tarafından analiz edilir.
6. Ara analizler birleştirilir.
7. Final LLM çağrısı gerçekleştirilir.
8. ToolResult oluşturulur.
9. Orchestrator'a döndürülür.

---

## 10. Bağımlılıklar

DocumentAnalysisTool aşağıdaki bileşenleri bilir;

- PDFLoader
- LLMService
- Settings
- Context
- ToolResult

---

## 11. Bilmediği Bileşenler

DocumentAnalysisTool;

- Brain
- Registry
- Orchestrator
- EmbeddingService
- VectorStore
- API

bileşenlerini bilmez.

---

## 12. Sorumlulukları

- PDF dosyasını okumak.
- Metni chunk'lara ayırmak.
- Chunk'ları LLM ile analiz etmek.
- Ara analizleri birleştirmek.
- Final LLM çağrısını gerçekleştirmek.
- ToolResult üretmek.

---

## 13. Sorumlu Olmadığı İşler

DocumentAnalysisTool;

- Tool seçmez.
- Routing yapmaz.
- Embedding üretmez.
- Similarity Search yapmaz.
- Vector Store kullanmaz.
- BrainResponse üretmez.
- Context güncellemez.
- API cevabı üretmez.

---

## 14. Tasarım Kararları

- `DocumentAnalysisTool`, `BaseTool` sınıfından kalıtım alacaktır.
- PDF okuma işlemi yalnızca PDFLoader üzerinden gerçekleştirilecektir.
- Chunking Tool içerisinde `_split_text()` private metodu ile gerçekleştirilecektir.
- Chunk boyutu ve overlap değerleri Settings üzerinden alınacaktır.
- İlk sürüm varsayılanları chunk boyutu için 8000, overlap için 500 karakterdir.
- Her chunk için bir ara LLM çağrısı gerçekleştirilecektir.
- Ara analizler tek bir final LLM çağrısında birleştirilecektir.
- İlk sürümde sabit maksimum chunk sayısı bulunmayacaktır.
- Sayfa sayısı chunking kriteri olarak kullanılmayacaktır.
- EmbeddingService ve VectorStore kullanılmayacaktır.

---

## 15. Alternatif Tasarımlar

### PDFLoader'ın chunking yapması

**Reddedildi.**

Sebep;

PDF okuma ve metin parçalama farklı sorumluluklardır.

---

### Embedding ve Vector Search kullanılması

**Reddedildi.**

Sebep;

DocumentAnalysisTool'un amacı belirli bir bilgi parçasını retrieval ile bulmak değil, dokümanın genelini analiz etmektir.

Bu nedenle PDFQATool'dan farklı olarak retrieval pipeline'ına ihtiyaç duymaz.

---

### Sabit sayfa sayısına göre chunking

**Reddedildi.**

Sebep;

PDF sayfalarının içerdiği metin miktarı değişken olabilir.

Metin uzunluğu daha tutarlı bir chunking kriteridir.

---

### Maksimum chunk sayısı belirlemek

**İlk sürümde tercih edilmedi.**

Sebep;

Büyük dokümanlarda belgenin bir bölümünün analiz dışında kalmasına neden olabilir.

İlk sürümde tüm doküman analiz edilir.

Performans ve maliyet sorunları ortaya çıkarsa ileride batch processing veya hierarchical summarization eklenebilir.

---

## 16. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Hierarchical Summarization
- Batch Processing
- Parallel LLM Requests
- Streaming Analysis
- Structured Analysis Output
- Citation Support
- Çoklu doküman analizi

gibi özellikler eklenebilir.

---

## 17. Implementasyon Notları

- `chunk_size` ve `chunk_overlap` değerleri Settings üzerinden alınacaktır.
- Chunking için `_split_text()` private metodu kullanılacaktır.
- Her chunk için bir ara analiz üretilecektir.
- Ara analizler final LLM çağrısına gönderilecektir.
- Tool sonucu her zaman `ToolResult` olarak döndürülecektir.
- Tool başarılı olduğunda `output` alanında final analiz bulunacaktır.
- Tool beklenen bir işlem hatasıyla karşılaşırsa `success=False` ve `error` alanı kullanılacaktır.

# ============================================================================

# 23. BRAIN PROMPT SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik          | Değer                                               |
| ---------------- | --------------------------------------------------- |
| Katman           | Prompts                                             |
| Dosya            | `prompts/brain_prompt.py`                           |
| Public Functions | `build_routing_prompt()`, `build_response_prompt()` |
| Kullanan         | `Brain`                                             |
| Çıktı            | `str`                                               |
| Durum            | Stateless                                           |
| İş Mantığı       | İçermez                                             |

---

# 1. Amacı

`brain_prompt.py`, Brain tarafından gerçekleştirilen karar verme işlemleri için gerekli LLM promptlarını oluşturan modüldür.

Prompt oluşturma sorumluluğunu `Brain` sınıfından ayırarak promptların ayrı ve düzenli bir modülde tutulmasını sağlar.

Modül yalnızca prompt metni üretir.

---

# 2. Neden Var?

Promptların doğrudan `Brain` sınıfı içerisinde tutulması;

- Brain sınıfının gereksiz şekilde büyümesine,
- Prompt metinlerinin iş mantığıyla iç içe geçmesine,
- Promptların değiştirilmesinin ve test edilmesinin zorlaşmasına

neden olabilir.

Bu nedenle Brain'e ait prompt üretimi ayrı bir modülde tutulacaktır.

---

# 3. Sistemdeki Konumu

```text
Brain
   │
   ▼
brain_prompt.py
   │
   ▼
Prompt (str)
   │
   ▼
LLM Service
```

`brain_prompt.py` yalnızca prompt oluşturur.

LLM çağrısı `Brain` tarafından `LLMService` üzerinden gerçekleştirilir.

---

# 4. Public API

## build_routing_prompt()

```python
def build_routing_prompt(
    user_input: str,
    tools: list[BaseTool]
) -> str
```

İlk Brain çağrısında kullanılan Routing Mode promptunu oluşturur.

Bu prompt;

- Kullanıcının isteğini,
- Kullanılabilir Tool'ları,
- Tool isimlerini,
- Tool açıklamalarını,
- Karar verme kurallarını,
- Beklenen JSON formatını

LLM'e aktarır.

---

## build_response_prompt()

```python
def build_response_prompt(
    user_input: str,
    tool_result: ToolResult
) -> str
```

Bir Tool çalıştırıldıktan sonra yapılan ikinci Brain çağrısında kullanılan Response Mode promptunu oluşturur.

Bu prompt;

- Kullanıcının ilk isteğini,
- Tool tarafından üretilen sonucu,
- Nihai cevap üretme kurallarını,
- Beklenen JSON formatını

LLM'e aktarır.

Response Mode'da yeniden Tool seçimi yapılmasını istemez.

---

# 5. Routing Prompt Kontratı

Routing Mode promptu LLM'den yalnızca aşağıdaki karar türlerinden birini üretmesini istemelidir:

- `USE_TOOL`
- `DIRECT_RESPONSE`
- `ASK_USER`

LLM çıktısı geçerli bir JSON olmalıdır.

### USE_TOOL

```json
{
  "decision": "USE_TOOL",
  "tool_name": "pdf_qa",
  "response": null
}
```

Bu durumda:

- `decision` → `USE_TOOL`
- `tool_name` → kullanılacak Tool'un adı
- `response` → `null`

olmalıdır.

---

### DIRECT_RESPONSE

```json
{
  "decision": "DIRECT_RESPONSE",
  "tool_name": null,
  "response": "..."
}
```

Bu durumda:

- `decision` → `DIRECT_RESPONSE`
- `tool_name` → `null`
- `response` → kullanıcıya verilecek cevap

olmalıdır.

---

### ASK_USER

```json
{
  "decision": "ASK_USER",
  "tool_name": null,
  "response": "..."
}
```

Bu durumda:

- `decision` → `ASK_USER`
- `tool_name` → `null`
- `response` → kullanıcıdan istenecek ek bilgi

olmalıdır.

---

# 6. Response Prompt Kontratı

Response Mode promptu yalnızca nihai kullanıcı cevabının oluşturulmasını istemelidir.

Bu aşamada tekrar Tool seçimi yapılmamalıdır.

LLM çıktısı aşağıdaki yapıya uygun JSON olmalıdır:

```json
{
  "decision": "DIRECT_RESPONSE",
  "tool_name": null,
  "response": "..."
}
```

Response Mode'da:

```text
decision = DIRECT_RESPONSE
tool_name = null
response = final answer
```

olması beklenir.

---

# 7. Tool Bilgilerinin Kullanımı

Routing promptu kendisine verilen `tools` listesini kullanır.

Her Tool için aşağıdaki bilgiler prompta aktarılır:

```python
tool.name
tool.description
```

Örnek:

```text
Available Tools:

pdf_qa
Answers questions about uploaded PDF documents.

document_analysis
Analyzes uploaded PDF documents.
```

`brain_prompt.py` Registry'ye doğrudan erişmez.

Tool listesi Brain tarafından Registry üzerinden alınır ve prompt builder'a aktarılır.

---

# 8. Prompt İçerisindeki Temel Kurallar

Routing promptu LLM'e;

- Yalnızca tanımlı Tool'ları kullanması,
- Tool adını doğru şekilde döndürmesi,
- Tool gerekmiyorsa `DIRECT_RESPONSE` seçmesi,
- Kullanıcı isteğini yerine getirmek için bilgi eksikse `ASK_USER` seçmesi,
- Her durumda tanımlanan JSON formatına uyması

gerektiğini belirtmelidir.

Response promptu ise LLM'e;

- Tool sonucunu temel almasını,
- Tool sonucunda bulunmayan bilgileri uydurmamasını,
- Kullanıcının ilk isteğini dikkate almasını,
- Kullanıcıya gönderilecek doğal ve anlaşılır nihai cevabı üretmesini,
- `DIRECT_RESPONSE` formatında JSON döndürmesini

belirtmelidir.

---

# 9. Girdi Formatı

### Routing Mode

```python
user_input: str
tools: list[BaseTool]
```

### Response Mode

```python
user_input: str
tool_result: ToolResult
```

---

# 10. Çıktı Formatı

Her iki public function yalnızca:

```python
str
```

döndürür.

Prompt modülü;

- `BrainResponse`
- `ToolResult`
- `AgentResponse`

gibi modeller üretmez.

---

# 11. Sorumlulukları

- Routing promptunu oluşturmak.
- Response promptunu oluşturmak.
- Tool bilgilerini prompt formatına dönüştürmek.
- LLM'in uyması gereken karar kurallarını prompta eklemek.
- Beklenen JSON response formatını prompt içerisinde tanımlamak.

---

# 12. Sorumlu Olmadığı İşler

`brain_prompt.py`;

- LLM çağırmaz.
- JSON parse etmez.
- `BrainResponse` oluşturmaz.
- Tool çalıştırmaz.
- Registry'ye doğrudan erişmez.
- Context değiştirmez.
- Karar vermez.

---

# 13. Tasarım Kararları

- Modül stateless olacaktır.
- Yalnızca iki public function bulunacaktır.
- Promptlar verilen inputlardan üretilecektir.
- Prompt modülü LLM sağlayıcısını bilmeyecektir.
- Prompt modülü Registry'yi doğrudan kullanmayacaktır.
- JSON parse işlemi Brain tarafından gerçekleştirilecektir.
- Prompt üretimi ile LLM iletişimi birbirinden ayrılacaktır.

---

# 14. Alternatif Tasarımlar

## Promptların Brain sınıfı içerisinde tutulması

**Reddedildi.**

Sebep;

Prompt metinlerinin Brain iş mantığı ile iç içe geçmesine ve Brain sınıfının gereksiz şekilde büyümesine neden olur.

---

## Prompt modülünün LLM çağırması

**Reddedildi.**

Sebep;

Prompt oluşturma ve LLM iletişimi farklı sorumluluklardır.

LLM iletişimi `LLMService` tarafından gerçekleştirilir.

---

## Prompt modülünün JSON parse etmesi

**Reddedildi.**

Sebep;

Prompt modülünün görevi yalnızca prompt üretmektir.

LLM çıktısının parse edilmesi ve `BrainResponse` oluşturulması Brain'in sorumluluğudur.

---

## Prompt modülünün Registry'ye doğrudan erişmesi

**Reddedildi.**

Sebep;

Prompt modülü Tool kayıt sistemini bilmemelidir.

Tool listesi Brain tarafından sağlanarak prompt builder'a aktarılmalıdır.

---

# 15. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda;

- Farklı routing stratejileri,
- Prompt versiyonları,
- Farklı response formatları,
- Prompt template yönetimi,
- Prompt optimizasyonu

eklenebilir.

Bu özellikler mevcut yapının temel sorumluluklarını değiştirmeden eklenebilir.

---

# 16. Implementasyon Notları

- Prompt metinleri `prompts/brain_prompt.py` içerisinde tutulacaktır.
- Routing promptu `build_routing_prompt()` tarafından oluşturulacaktır.
- Response promptu `build_response_prompt()` tarafından oluşturulacaktır.
- Tool listesi Brain tarafından sağlanacaktır.
- Tool bilgileri `name` ve `description` alanlarından alınacaktır.
- Her iki function da `str` döndürecektir.
- LLM çağrısı Brain içerisinde `LLMService` üzerinden gerçekleştirilecektir.
- LLM çıktısının JSON parse edilmesi Brain'in sorumluluğundadır.

# ============================================================================

# 24. PDF QA PROMPT SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik         | Değer                      |
| --------------- | -------------------------- |
| Katman          | Prompts                    |
| Dosya           | `prompts/pdf_qa_prompt.py` |
| Public Function | `build_pdf_qa_prompt()`    |
| Kullanan        | `PDFQATool`                |
| Çıktı           | `str`                      |
| Durum           | Stateless                  |
| İş Mantığı      | İçermez                    |

---

# 1. Amacı

`pdf_qa_prompt.py`, `PDFQATool` tarafından gerçekleştirilen RAG tabanlı soru-cevap işlemi için LLM promptunu oluşturan modüldür.

Modül, kullanıcı sorusu ile VectorStore tarafından bulunan ilgili doküman parçalarını birleştirerek LLM'e gönderilecek promptu üretir.

---

# 2. Neden Var?

RAG promptunun doğrudan `PDFQATool` içerisinde oluşturulması Tool sınıfının retrieval ve prompt oluşturma sorumluluklarını aynı yerde toplamasına neden olur.

Prompt oluşturma işleminin ayrı bir modülde tutulması;

- Tool kodunu sadeleştirir.
- Promptların bağımsız olarak değiştirilmesini sağlar.
- Promptların bağımsız olarak test edilmesini kolaylaştırır.
- Prompt mantığının retrieval mantığından ayrılmasını sağlar.

---

# 3. Sistemdeki Konumu

```text
PDFQATool
    │
    ├── VectorStore.search()
    │        │
    │        ▼
    │   relevant_chunks
    │
    ▼
pdf_qa_prompt.py
    │
    ▼
Prompt (str)
    │
    ▼
LLMService
```

`pdf_qa_prompt.py` yalnızca prompt üretir.

LLM çağrısı `PDFQATool` tarafından `LLMService` üzerinden gerçekleştirilir.

---

# 4. Public API

```python
def build_pdf_qa_prompt(
    question: str,
    relevant_chunks: list[str]
) -> str
```

Kullanıcının sorusunu ve VectorStore tarafından bulunan ilgili chunk'ları kullanarak RAG promptunu oluşturur.

---

# 5. Prompt Yapısı

Prompt aşağıdaki temel bölümlerden oluşmalıdır:

```text
System Instructions
        │
        ▼
Relevant Context
        │
        ▼
User Question
```

Relevant Context bölümü ilgili chunk'ları numaralandırılmış şekilde içermelidir.

Örnek:

```text
[Context 1]
...

[Context 2]
...

[Context 3]
...
```

---

# 6. Prompt Kuralları

Prompt LLM'e aşağıdaki kuralları açıkça belirtmelidir:

- Soruyu verilen context'e dayanarak cevapla.
- Context'te bulunmayan bilgileri uydurma.
- Context soruyu cevaplamak için yeterli değilse bunu açıkça belirt.
- Kullanıcının sorusuna doğrudan cevap ver.
- Kullanıcının kullandığı dile uygun şekilde cevap üret.
- Gereksiz şekilde context'i tekrar etme.
- Cevabı mümkün olduğunca açık ve anlaşılır oluştur.

---

# 7. Girdi Formatı

```python
question: str
relevant_chunks: list[str]
```

Örnek:

```python
question = "Transformer nasıl çalışır?"

relevant_chunks = [
    "Transformer architecture...",
    "Self-attention mechanism...",
    "Encoder and decoder..."
]
```

---

# 8. Çıktı Formatı

```python
str
```

Fonksiyon yalnızca LLM'e gönderilecek prompt metnini döndürür.

LLM cevabını üretmez.

---

# 9. LLM Response Formatı

PDF QA promptu LLM'den JSON formatında cevap istemez.

LLM'in doğrudan doğal dilde bir cevap üretmesi beklenir.

Örnek:

```text
Transformer, self-attention mekanizmasını kullanarak...
```

Bu çıktı daha sonra `PDFQATool` tarafından:

```python
ToolResult(
    success=True,
    output=answer
)
```

şeklinde ToolResult'a dönüştürülür.

---

# 10. Citation Kararı

İlk sürümde zorunlu citation formatı kullanılmayacaktır.

Context'ler prompt içerisinde numaralandırılacaktır:

```text
[Context 1]
[Context 2]
[Context 3]
```

Ancak LLM'in cevabında `[1]`, `[2]` gibi kaynak referansları vermesi zorunlu tutulmayacaktır.

Citation desteği gelecekte eklenebilir.

---

# 11. Sorumlulukları

- Kullanıcı sorusunu prompta eklemek.
- Relevant chunk'ları prompta eklemek.
- Context'lerin numaralandırılmasını sağlamak.
- RAG cevaplama kurallarını prompta eklemek.
- LLM'den beklenen doğal dil cevabının çerçevesini belirlemek.

---

# 12. Sorumlu Olmadığı İşler

`pdf_qa_prompt.py`;

- PDF okumaz.
- Chunk oluşturmaz.
- Embedding üretmez.
- Retrieval yapmaz.
- VectorStore kullanmaz.
- LLM çağırmaz.
- ToolResult oluşturmaz.
- Context güncellemez.

---

# 13. Tasarım Kararları

- Modül stateless olacaktır.
- Tek bir public function bulunacaktır.
- Prompt yalnızca kendisine verilen inputlardan oluşturulacaktır.
- Retrieval sonuçlarının nasıl üretildiğini bilmeyecektir.
- LLM sağlayıcısını bilmeyecektir.
- JSON response formatı zorunlu tutulmayacaktır.
- Citation formatı ilk sürümde zorunlu olmayacaktır.
- Context parçaları prompt içerisinde numaralandırılacaktır.
- Fonksiyon yalnızca `str` döndürecektir.

---

# 14. Alternatif Tasarımlar

## Promptun PDFQATool içerisinde tamamen oluşturulması

**Reddedildi.**

Sebep;

Tool'un retrieval ve RAG prompt oluşturma sorumluluklarının birbirine fazla bağlanmasını önlemek.

---

## Prompt modülünün LLM çağırması

**Reddedildi.**

Sebep;

Prompt oluşturma ve LLM iletişimi farklı sorumluluklardır.

LLM iletişimi `LLMService` tarafından gerçekleştirilir.

---

## LLM'den JSON cevap istenmesi

**Reddedildi.**

Sebep;

PDF QA Tool'un çıktısı doğal dil cevabıdır.

Bu aşamada ek JSON parsing işlemi gereksiz karmaşıklık oluşturur.

---

## Citation'ların zorunlu tutulması

**Şimdilik tercih edilmedi.**

Sebep;

İlk sürümde temel PDF soru-cevap işlevine odaklanılacaktır.

Citation desteği ilerleyen sürümlerde eklenebilir.

---

# 15. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Citation Support
- Kaynak numaralandırma
- Sayfa numarası gösterimi
- Cevap uzunluğu kontrolü
- Farklı RAG prompt stratejileri
- Dil ve ton kontrolü
- Reranker çıktısının prompta eklenmesi

gibi özellikler eklenebilir.

---

# 16. Implementasyon Notları

- Prompt `build_pdf_qa_prompt()` tarafından oluşturulacaktır.
- Kullanıcı sorusu prompta eklenecektir.
- Relevant chunk'lar `[Context N]` formatında prompta eklenecektir.
- LLM'e verilen context dışındaki bilgilerin uydurulmaması talimatı verilecektir.
- LLM çağrısı `PDFQATool` tarafından `LLMService.generate()` üzerinden gerçekleştirilecektir.
- LLM'den dönen ham metin `PDFQATool` tarafından `ToolResult.output` alanına aktarılacaktır.
- Prompt modülü yalnızca `str` döndürecektir.

# ============================================================================

# 25. DOCUMENT ANALYSIS PROMPT SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik          | Değer                                                            |
| ---------------- | ---------------------------------------------------------------- |
| Katman           | Prompts                                                          |
| Dosya            | `prompts/document_analysis_prompt.py`                            |
| Public Functions | `build_chunk_analysis_prompt()`, `build_final_analysis_prompt()` |
| Kullanan         | `DocumentAnalysisTool`                                           |
| Çıktı            | `str`                                                            |
| Durum            | Stateless                                                        |
| İş Mantığı       | İçermez                                                          |

---

# 1. Amacı

`document_analysis_prompt.py`, `DocumentAnalysisTool` tarafından gerçekleştirilen doküman analizinin iki farklı aşaması için LLM promptlarını oluşturan modüldür.

Bu iki aşama;

1. Chunk Analysis
2. Final Analysis

olarak ayrılır.

Modül yalnızca prompt metni üretir.

---

# 2. Neden Var?

`DocumentAnalysisTool` içerisinde birden fazla LLM çağrısı gerçekleştirilmektedir.

Promptların doğrudan Tool içerisinde oluşturulması;

- Tool sınıfının gereksiz şekilde büyümesine,
- Analiz mantığı ile prompt mantığının birbirine karışmasına,
- Promptların değiştirilmesinin ve test edilmesinin zorlaşmasına

neden olabilir.

Bu nedenle Document Analysis promptları ayrı bir modülde tutulacaktır.

---

# 3. Sistemdeki Konumu

```text
DocumentAnalysisTool
         │
         ▼
document_analysis_prompt.py
         │
    ┌────┴────┐
    ▼         ▼
Chunk       Final
Prompt      Prompt
    │         │
    └────┬────┘
         ▼
    LLM Service
```

`document_analysis_prompt.py` LLM çağrısı gerçekleştirmez.

LLM çağrıları `DocumentAnalysisTool` tarafından `LLMService` üzerinden yapılır.

---

# 4. Public API

## build_chunk_analysis_prompt()

```python
def build_chunk_analysis_prompt(
    user_request: str,
    chunk: str
) -> str
```

Tek bir PDF chunk'ının kullanıcı isteği doğrultusunda analiz edilmesi için gerekli promptu oluşturur.

---

## build_final_analysis_prompt()

```python
def build_final_analysis_prompt(
    user_request: str,
    analyses: list[str]
) -> str
```

Chunk analizlerinden elde edilen ara sonuçları kullanarak nihai doküman analizinin oluşturulması için gerekli promptu oluşturur.

---

# 5. Chunk Analysis Prompt Kontratı

Chunk Analysis promptu aşağıdaki bilgileri içermelidir:

- Kullanıcının analiz talebi.
- Analiz edilecek tek chunk.
- Yalnızca verilen chunk'a dayanarak analiz yapılması gerektiği.
- Chunk içerisinde bulunmayan bilgilerin uydurulmaması gerektiği.
- Chunk'ın dokümanın yalnızca bir bölümü olduğunun dikkate alınması.

Örnek yapı:

```text
User Request:
Bu PDF'yi 10 maddede özetle.

Document Chunk:
...

Task:
Yukarıdaki chunk'ı kullanıcının isteği doğrultusunda analiz et.
```

LLM çıktısı düz metin olarak beklenir.

---

# 6. Final Analysis Prompt Kontratı

Final Analysis promptu aşağıdaki bilgileri içermelidir:

- Kullanıcının orijinal analiz talebi.
- Tüm ara analizler.
- Ara analizleri tek bir tutarlı sonuca dönüştürme talimatı.
- Kullanıcının istediği formatın korunması.
- Ara analizlerde bulunmayan bilgilerin uydurulmaması.

Ara analizler numaralandırılmış şekilde prompta eklenmelidir.

Örnek:

```text
User Request:
Bu PDF'yi 10 maddede özetle.

[Analysis 1]
...

[Analysis 2]
...

[Analysis 3]
...

Task:
Yukarıdaki ara analizleri birleştirerek kullanıcının isteğine uygun
tek bir nihai analiz oluştur.
```

---

# 7. Chunk Analysis Kuralları

Chunk Analysis promptu LLM'e;

- Yalnızca verilen chunk'a dayanmasını,
- Kullanıcının istediği analiz türünü dikkate almasını,
- Chunk'ta bulunmayan bilgileri eklememesini,
- Chunk'ın dokümanın tamamını temsil etmeyebileceğini dikkate almasını

belirtmelidir.

Chunk Analysis aşamasında dokümanın tamamı hakkında kesin sonuç çıkarılması istenmemelidir.

---

# 8. Final Analysis Kuralları

Final Analysis promptu LLM'e;

- Kullanıcının orijinal isteğini dikkate almasını,
- Tüm ara analizleri birlikte değerlendirmesini,
- Tek ve tutarlı bir cevap oluşturmasını,
- Gereksiz tekrarları azaltmasını,
- Kullanıcının istediği formatı korumasını,
- Ara analizlerde bulunmayan bilgileri uydurmamasını

belirtmelidir.

Final cevap, `DocumentAnalysisTool` tarafından kullanıcıya doğrudan gönderilmeyecek; `ToolResult` üzerinden tekrar Brain'e aktarılacaktır.

---

# 9. Girdi Formatı

## Chunk Analysis

```python
user_request: str
chunk: str
```

---

## Final Analysis

```python
user_request: str
analyses: list[str]
```

---

# 10. Çıktı Formatı

Her iki public function:

```python
str
```

döndürür.

Prompt modülü herhangi bir framework modeli üretmez.

---

# 11. Analizlerin Prompt İçerisinde Gösterimi

Final Analysis promptunda ara analizler numaralandırılmış şekilde gösterilmelidir.

Örnek:

```text
[Analysis 1]
...

[Analysis 2]
...

[Analysis 3]
...
```

Bu yapı, final LLM çağrısında farklı ara sonuçların birbirinden ayrılmasını kolaylaştırır.

---

# 12. Response Formatı

Chunk Analysis ve Final Analysis promptları LLM'den JSON istemez.

LLM çıktıları düz metin olarak beklenir.

Örnek:

```text
Ana konu, modelin dikkat mekanizmasını kullanarak...
```

JSON parsing yapılmayacaktır.

---

# 13. Citation Kararı

İlk sürümde citation formatı zorunlu olmayacaktır.

Ara analizlerde veya final analizde kaynak numaraları istenmeyecektir.

Citation desteği ilerleyen sürümlerde eklenebilir.

---

# 14. Sorumlulukları

- Chunk Analysis promptunu oluşturmak.
- Final Analysis promptunu oluşturmak.
- Kullanıcı talebini promptlara aktarmak.
- Chunk Analysis için ilgili chunk'ı prompta eklemek.
- Final Analysis için ara analizleri prompta eklemek.
- LLM'e bilgi sınırlarını ve cevaplama kurallarını belirtmek.

---

# 15. Sorumlu Olmadığı İşler

`document_analysis_prompt.py`;

- PDF okumaz.
- Chunk oluşturmaz.
- LLM çağırmaz.
- Ara analiz üretmez.
- Ara analizleri kendisi birleştirmez.
- ToolResult oluşturmaz.
- Context güncellemez.
- Embedding üretmez.
- VectorStore kullanmaz.

---

# 16. Tasarım Kararları

- Modül stateless olacaktır.
- İki public function bulunacaktır.
- Chunk Analysis ve Final Analysis için ayrı promptlar kullanılacaktır.
- Chunking mantığı prompt modülünde bulunmayacaktır.
- `CHUNK_SIZE` veya `CHUNK_OVERLAP` gibi değerler prompt modülünü ilgilendirmeyecektir.
- LLM sağlayıcısı prompt modülü tarafından bilinmeyecektir.
- Prompt fonksiyonları yalnızca `str` döndürecektir.
- JSON response formatı kullanılmayacaktır.
- Citation formatı ilk sürümde zorunlu olmayacaktır.

---

# 17. Alternatif Tasarımlar

## Promptların DocumentAnalysisTool içerisinde tutulması

**Reddedildi.**

Sebep;

Tool'un doküman analiz mantığı ile prompt oluşturma mantığının birbirine fazla bağlanmasını önlemek.

---

## Tek bir prompt fonksiyonu kullanılması

**Reddedildi.**

Sebep;

Chunk Analysis ve Final Analysis farklı amaçlara ve farklı girdilere sahiptir.

Bu nedenle iki ayrı prompt fonksiyonu kullanılacaktır.

---

## Chunk Analysis için embedding ve retrieval kullanılması

**Reddedildi.**

Sebep;

DocumentAnalysisTool'un amacı dokümanın parçaları hakkında genel analizler üretmektir.

Retrieval işlemi PDFQATool'un sorumluluğundadır.

---

## Prompt modülünün LLM çağırması

**Reddedildi.**

Sebep;

Prompt oluşturma ve LLM iletişimi farklı sorumluluklardır.

LLM iletişimi `LLMService` tarafından gerçekleştirilecektir.

---

# 18. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde;

- Farklı analiz türleri
- Structured Analysis Output
- Citation-aware Analysis
- Hierarchical Summarization
- Farklı summarization stratejileri
- Çoklu doküman analizi
- Analiz güven skoru

gibi özellikler eklenebilir.

---

# 19. Implementasyon Notları

- Chunk Analysis promptu `build_chunk_analysis_prompt()` tarafından oluşturulacaktır.
- Final Analysis promptu `build_final_analysis_prompt()` tarafından oluşturulacaktır.
- Chunk Analysis için `user_request` ve `chunk` kullanılacaktır.
- Final Analysis için `user_request` ve `analyses` kullanılacaktır.
- Final promptunda ara analizler `[Analysis N]` formatında gösterilecektir.
- Her iki function da yalnızca `str` döndürecektir.
- LLM çağrıları `DocumentAnalysisTool` tarafından `LLMService.generate()` üzerinden gerçekleştirilecektir.
- Prompt modülü herhangi bir framework bileşenini çalıştırmayacaktır.

# ============================================================================

# 26. SETTINGS SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik      | Değer                          |
| ------------ | ------------------------------ |
| Katman       | Config                         |
| Dosya        | `config/settings.py`           |
| Public Class | `Settings`                     |
| Oluşturan    | `main.py`                      |
| Kullanan     | Services, Tools                |
| Yaşam Süresi | Uygulama Süresi Boyunca        |
| İş Mantığı   | İçermez                        |
| Veri Kaynağı | Environment Variables / `.env` |

---

# 1. Amacı

`Settings`, uygulamanın çalışma davranışını belirleyen configuration değerlerini merkezi olarak yönetmek için kullanılan config modelidir.

Kod içerisinde hard-code edilmemesi gereken ve uygulamanın çalışma ortamına veya davranışına göre değiştirilebilen değerler `Settings` üzerinden sağlanır.

İlk sürümde yalnızca gerçekten ihtiyaç duyulan configuration değerleri bulunacaktır.

---

# 2. Neden Var?

Configuration değerlerinin farklı Python dosyalarına dağılması;

- Kod tekrarına,
- Configuration değişikliklerinin zorlaşmasına,
- Secret bilgilerin kaynak koda yazılmasına,
- Ortama göre farklı ayarların kullanılmasının zorlaşmasına

neden olabilir.

Bu nedenle uygulamanın gerekli configuration değerleri merkezi bir `Settings` modeli üzerinden yönetilecektir.

---

# 3. Sistemdeki Konumu

```text
Environment Variables / .env
              │
              ▼
           Settings
              │
      ┌───────┼──────────────┐
      ▼       ▼              ▼
     LLM   Embedding        Tools
   Service  Service
```

`Settings` yalnızca configuration değerlerini sağlar.

Configuration değerlerinin nasıl kullanılacağı ilgili Service veya Tool'un sorumluluğundadır.

---

# 4. Public API

```python
class Settings(BaseSettings)
```

Uygulamanın configuration değerlerine attribute'lar üzerinden erişim sağlar.

Örnek:

```python
settings.gemini_api_key
settings.model_name
settings.embedding_model_name
settings.chunk_size
settings.chunk_overlap
settings.top_k
```

---

# 5. Configuration Alanları

İlk sürümde yalnızca aşağıdaki alanlar bulunacaktır:

```text
GEMINI_API_KEY
MODEL_NAME
EMBEDDING_MODEL_NAME
CHUNK_SIZE
CHUNK_OVERLAP
TOP_K
```

---

## 5.1 gemini_api_key

Gemini API'ye erişmek için kullanılan secret bilgidir.

Environment variable:

```text
GEMINI_API_KEY
```

Bu değer kaynak kod içerisinde hard-code edilmeyecektir.

Varsayılan değeri olmayacaktır.

API key bulunmuyorsa Settings oluşturulurken configuration hatası oluşmalıdır.

---

## 5.2 model_name

LLMService tarafından kullanılacak LLM modelinin adıdır.

Environment variable:

```text
MODEL_NAME
```

Örnek:

```text
gemini-2.5-flash
```

Model adı kod içerisinde hard-code edilmeyecek ve configuration üzerinden değiştirilebilir olacaktır.

---

## 5.3 embedding_model_name

EmbeddingService tarafından kullanılacak embedding modelinin adıdır.

Environment variable:

```text
EMBEDDING_MODEL_NAME
```

Embedding modelinin belirlenmesi ve değiştirilmesi configuration üzerinden yapılacaktır.

İlk sürümde tek bir embedding modeli kullanılacaktır.

---

## 5.4 chunk_size

Metin chunking sırasında kullanılacak maksimum temel karakter uzunluğudur.

Environment variable:

```text
CHUNK_SIZE
```

İlk sürümde:

```text
8000 karakter
```

olarak kullanılacaktır.

Bu değer;

- `PDFQATool`
- `DocumentAnalysisTool`

tarafından kullanılabilir.

---

## 5.5 chunk_overlap

Ardışık chunk'lar arasında tutulacak ortak karakter miktarıdır.

Environment variable:

```text
CHUNK_OVERLAP
```

İlk sürümde:

```text
500 karakter
```

olarak kullanılacaktır.

Amaç, chunk sınırlarında bağlam kaybını azaltmaktır.

---

## 5.6 top_k

PDFQATool tarafından gerçekleştirilen similarity search sırasında döndürülecek ilgili chunk sayısını belirler.

Environment variable:

```text
TOP_K
```

İlk sürümde:

```text
5
```

olarak kullanılacaktır.

---

# 6. Configuration Kaynakları

Configuration değerleri environment variable üzerinden okunacaktır.

Geliştirme ortamında `.env` dosyası kullanılabilir.

Örnek:

```text
GEMINI_API_KEY=...
MODEL_NAME=...
EMBEDDING_MODEL_NAME=...
CHUNK_SIZE=8000
CHUNK_OVERLAP=500
TOP_K=5
```

`.env` dosyası kaynak kontrol sistemine commit edilmeyecektir.

---

# 7. Varsayılan Değerler

Aşağıdaki değerler ilk sürümde varsayılan olarak kullanılacaktır:

```text
MODEL_NAME
→ gemini-2.5-flash

CHUNK_SIZE
→ 8000

CHUNK_OVERLAP
→ 500

TOP_K
→ 5
```

`GEMINI_API_KEY` için varsayılan değer bulunmayacaktır.

`EMBEDDING_MODEL_NAME` için kullanılacak model uygulama implementasyonu sırasında kesinleştirilecektir. Bu alan zorunlu configuration olarak kabul edilecektir.

---

# 8. Girdi Formatı

`Settings`, environment variable değerlerini okuyarak oluşturulur.

Örnek:

```python
settings = Settings()
```

Environment variable değerleri uygun Python tiplerine dönüştürülmelidir.

Örneğin:

```text
CHUNK_SIZE=8000
```

değeri:

```python
settings.chunk_size == 8000
```

şeklinde kullanılmalıdır.

---

# 9. Çıktı Formatı

Configuration değerlerine Python attribute'ları üzerinden erişilir.

Örnek:

```python
settings.model_name
settings.chunk_size
settings.top_k
```

---

# 10. Validasyon Kuralları

- `gemini_api_key` boş olmamalıdır.
- `model_name` boş olmamalıdır.
- `embedding_model_name` boş olmamalıdır.
- `chunk_size` sıfırdan büyük olmalıdır.
- `chunk_overlap` sıfırdan büyük veya eşit olmalıdır.
- `chunk_overlap`, `chunk_size` değerinden küçük olmalıdır.
- `top_k` sıfırdan büyük olmalıdır.
- Configuration değerlerinin tipleri Pydantic tarafından doğrulanmalıdır.

---

# 11. Bağımlılıklar

Settings aşağıdaki yapıya bağımlıdır:

- Pydantic Settings

Framework içerisinde başka hiçbir bileşene bağımlı değildir.

---

# 12. Bilmediği Bileşenler

Settings;

- Brain
- Orchestrator
- Registry
- Tool
- Context
- BrainResponse
- ToolResult
- AgentResponse

bileşenlerini bilmez.

---

# 13. Sorumlulukları

- Configuration değerlerini yüklemek.
- Configuration değerlerini doğrulamak.
- Secret bilgileri environment üzerinden sağlamak.
- Uygulama genelinde merkezi configuration erişimi sağlamak.

---

# 14. Sorumlu Olmadığı İşler

Settings;

- LLM çağırmaz.
- Tool çalıştırmaz.
- PDF işlemez.
- Embedding üretmez.
- VectorStore yönetmez.
- Prompt oluşturmaz.
- Karar vermez.
- Service veya Tool oluşturmaz.

---

# 15. Tasarım Kararları

- `Settings`, Pydantic `BaseSettings` kullanılarak geliştirilecektir.
- Configuration değerleri environment variable üzerinden okunacaktır.
- Geliştirme ortamında `.env` dosyası kullanılabilir.
- API key kaynak kod içerisinde tutulmayacaktır.
- Configuration tek bir merkezi model üzerinden yönetilecektir.
- Settings iş mantığı içermeyecektir.
- İlk sürümde yalnızca gerçekten ihtiyaç duyulan configuration alanları bulunacaktır.
- Her sabit değer Settings içerisine alınmayacaktır.
- Sadece uygulamanın çalışma davranışını anlamlı şekilde değiştiren değerler configuration olarak tutulacaktır.

---

# 16. Configuration Sorumluluğunun Dağılımı

| Configuration          | Kullanan                            |
| ---------------------- | ----------------------------------- |
| `gemini_api_key`       | `LLMService`                        |
| `model_name`           | `LLMService`                        |
| `embedding_model_name` | `EmbeddingService`                  |
| `chunk_size`           | `PDFQATool`, `DocumentAnalysisTool` |
| `chunk_overlap`        | `PDFQATool`, `DocumentAnalysisTool` |
| `top_k`                | `PDFQATool`                         |

Settings yalnızca bu değerleri sağlar.

Bu değerlerin nasıl kullanılacağı ilgili Service veya Tool'un sorumluluğundadır.

---

# 17. Alternatif Tasarımlar

## Configuration değerlerinin doğrudan kod içerisinde tanımlanması

**Reddedildi.**

Sebep;

Configuration değişiklikleri için kaynak kodun değiştirilmesi gerekir.

---

## API key'in Python dosyasına yazılması

**Reddedildi.**

Sebep;

Secret bilgilerin kaynak kodda tutulması güvenlik açısından uygun değildir.

---

## Her Service veya Tool'un kendi configuration değerlerini tutması

**Reddedildi.**

Sebep;

Configuration değerlerinin farklı dosyalara dağılmasına ve yönetimin zorlaşmasına neden olur.

---

## Tüm sabitlerin Settings içerisine alınması

**Reddedildi.**

Sebep;

Her sabit configuration değildir.

Sadece çalışma davranışını değiştiren ve dışarıdan değiştirilmesi anlamlı olan değerler Settings içerisinde tutulacaktır.

---

# 18. Gelecekte Genişletme Noktaları

Gerçek bir ihtiyaç oluştuğunda aşağıdaki alanlar eklenebilir:

- LLM temperature
- Maximum output tokens
- API timeout
- Maximum PDF size
- Upload directory
- Logging configuration
- Environment / deployment configuration

Bu alanlar ilk sürümde bulunmayacaktır.

---

# 19. Implementasyon Notları

- `Settings`, uygulama başlangıcında `main.py` tarafından oluşturulacaktır.
- Oluşturulan Settings instance'ı gerekli Service ve Tool'lara dependency injection ile aktarılacaktır.
- `LLMService`, API key ve model adını Settings üzerinden alacaktır.
- `EmbeddingService`, embedding model adını Settings üzerinden alacaktır.
- `PDFQATool`, `chunk_size`, `chunk_overlap` ve `top_k` değerlerini Settings üzerinden alacaktır.
- `DocumentAnalysisTool`, `chunk_size` ve `chunk_overlap` değerlerini Settings üzerinden alacaktır.
- API key `.env` veya environment variable üzerinden sağlanacaktır.
- `.env` dosyası `.gitignore` içerisine eklenmelidir.

# ============================================================================

# 27. EXCEPTIONS SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik        | Değer                                                                                     |
| -------------- | ----------------------------------------------------------------------------------------- |
| Katman         | Core                                                                                      |
| Dosya          | `core/exceptions.py`                                                                      |
| Public Classes | `ToolNotFoundError`, `DuplicateToolError`, `InvalidBrainResponseError`, `LLMServiceError` |
| Oluşturan      | İlgili Agent / Service bileşenleri                                                        |
| Kullanan       | İlgili bileşenler / Orchestrator                                                          |
| İş Mantığı     | İçermez                                                                                   |

---

# 1. Amacı

`exceptions.py`, framework içerisinde özel olarak ele alınması gereken sistem ve kontrat hatalarını merkezi bir yerde tanımlamak için kullanılan core modülüdür.

Bu modül, Tool'ların normal çalışma sırasında ürettiği beklenen operasyonel hataları yönetmek için kullanılmaz.

Beklenen Tool hataları `ToolResult` üzerinden temsil edilir.

Exception yapısı yalnızca framework seviyesinde anlamlı olan hatalar için kullanılacaktır.

---

# 2. Neden Var?

Framework içerisinde bazı hatalar normal bir Tool çalıştırma sonucudur.

Örneğin;

- PDF okunamaması
- Geçersiz bir PDF
- Bir Tool içerisinde beklenen bir işlem hatası

bu durumda `ToolResult` ile temsil edilir.

Örneğin:

```python
ToolResult(
    success=False,
    error="PDF okunamadı."
)
```

Bu yaklaşım ToolResult specification içerisinde açıkça belirlenmiştir.

Ancak bazı hatalar bir Tool'un normal çalışma sonucu değildir.

Örneğin;

- Registry'de istenen Tool'un bulunmaması
- Aynı Tool'un iki kez aynı isimle kayıt edilmesi
- LLM çıktısının `BrainResponse` kontratına uymaması
- LLM Service'in model ile iletişim kuramaması

gibi durumlar framework seviyesinde hata kabul edilir.

Bu nedenle bu hatalar için özel exception sınıfları kullanılacaktır.

---

# 3. Hata Sınıflandırması

Framework içerisindeki hatalar iki temel kategoriye ayrılır.

## Tool Operasyon Hataları

Tool'un kendi görevini yerine getirirken karşılaştığı beklenen hatalardır.

Örneğin;

```text
PDF okunamadı.
Geçersiz PDF.
Dosya bulunamadı.
```

Bu tür hatalar:

```python
ToolResult(
    success=False,
    error="..."
)
```

ile temsil edilir.

---

## Framework / Service Hataları

Framework kontratının bozulması veya temel altyapı servislerinin beklenmeyen şekilde başarısız olması durumlarıdır.

Bu tür hatalar exception olarak temsil edilir.

---

# 4. Exception Hiyerarşisi

İlk sürümde aşağıdaki exception sınıfları bulunacaktır:

```text
Exception
│
├── ToolNotFoundError
├── DuplicateToolError
├── InvalidBrainResponseError
└── LLMServiceError
```

İlk sürümde daha karmaşık bir custom exception hiyerarşisi oluşturulmayacaktır.

YAGNI prensibi gereği yalnızca gerçekten ihtiyaç duyulan exception sınıfları bulunacaktır.

---

# 5. ToolNotFoundError

## Amacı

Registry'den istenen Tool'un kayıtlı olmaması durumunu temsil eder.

Registry specification içerisinde kayıtlı olmayan bir Tool istendiğinde hata oluşturulması gerektiği belirtilmiştir.

---

## Ne Zaman Fırlatılır?

Örneğin Brain:

```text
decision = USE_TOOL
tool_name = "pdf_qa"
```

kararı vermiştir.

Ancak Registry içerisinde:

```text
pdf_qa
```

isimli bir Tool bulunmamaktadır.

Bu durumda:

```python
ToolNotFoundError
```

fırlatılır.

---

## Fırlatan Bileşen

```text
Registry
```

---

## ToolResult Olmamasının Sebebi

Henüz herhangi bir Tool çalıştırılmamıştır.

Dolayısıyla ortada Tool operasyon sonucu bulunmamaktadır.

Bu nedenle hata `ToolResult` yerine exception olarak temsil edilir.

---

# 6. DuplicateToolError

## Amacı

Registry'ye aynı isimde birden fazla Tool kaydedilmesini engeller.

Registry specification içerisinde aynı isimde iki Tool'un kayıt edilemeyeceği belirtilmiştir.

---

## Ne Zaman Fırlatılır?

Örneğin:

```python
registry.register(PDFQATool())
registry.register(AnotherPDFQATool())
```

ve her iki Tool'un:

```python
name = "pdf_qa"
```

olması durumunda ikinci kayıt sırasında:

```python
DuplicateToolError
```

fırlatılır.

---

## Fırlatan Bileşen

```text
Registry
```

---

## Amacı

Registry içerisinde Tool isimlerinin benzersiz olmasını garanti eder.

Bu sayede Tool seçimi sırasında belirsizlik oluşmaz.

---

# 7. InvalidBrainResponseError

## Amacı

LLM tarafından Brain için üretilen çıktının `BrainResponse` kontratına uygun olmaması durumunu temsil eder.

Brain specification'a göre Brain LLM'den JSON formatında çıktı bekler ve geçersiz LLM çıktıları exception olarak ele alınır.

---

## Ne Zaman Fırlatılır?

Aşağıdaki durumlarda örneğin:

```text
Geçersiz JSON
Bilinmeyen decision
USE_TOOL kararında tool_name bulunmaması
DIRECT_RESPONSE kararında response bulunmaması
Yanlış alan tipleri
```

LLM çıktısı `BrainResponse` oluşturmak için kullanılamıyorsa:

```python
InvalidBrainResponseError
```

fırlatılır.

---

## Fırlatan Bileşen

```text
Brain
```

---

## İlgili Aşamalar

Brain içerisindeki;

```python
_parse_response()
_validate_response()
```

metotları bu exception'ı kullanabilir.

---

# 8. LLMServiceError

## Amacı

`LLMService` tarafından gerçekleştirilen LLM iletişiminin framework tarafından beklenmeyen şekilde başarısız olması durumunu temsil eder.

LLM Service dış bir modele iletişim sağlayan altyapı servisidir.

Bu nedenle model iletişimindeki servis seviyesindeki hatalar ayrı bir exception ile temsil edilecektir.

---

## Ne Zaman Fırlatılır?

Örneğin;

```text
LLM API çağrısı başarısız
Provider iletişim problemi
Beklenmeyen SDK hatası
```

gibi durumlarda `LLMServiceError` kullanılabilir.

---

## Fırlatan Bileşen

```text
LLMService
```

---

## İlk Sürüm Sınırı

İlk sürümde bu exception daha küçük exception sınıflarına bölünmeyecektir.

Örneğin aşağıdaki sınıflar oluşturulmayacaktır:

```text
LLMTimeoutError
LLMAuthenticationError
LLMRateLimitError
LLMProviderError
```

Bunlar ancak ileride gerçekten farklı hata davranışları gerektirdiğinde eklenebilir.

---

# 9. Hangi Hatalar Exception Olmayacak?

İlk sürümde aşağıdaki hatalar için ayrı exception sınıfları oluşturulmayacaktır.

## PDFNotFoundError

PDF'nin bulunamaması veya okunamaması Tool operasyon hatası olarak kabul edilir.

Tool;

```python
ToolResult(
    success=False,
    error="PDF okunamadı."
)
```

şeklinde sonuç döndürebilir.

---

## EmbeddingError

İlk sürümde EmbeddingService için ayrı bir custom exception sınıfı oluşturulmayacaktır.

Gerçek bir ihtiyaç ortaya çıktığında yeniden değerlendirilecektir.

---

## VectorStoreError

İlk sürümde VectorStore için ayrı bir custom exception sınıfı oluşturulmayacaktır.

Gerçek bir ihtiyaç ortaya çıktığında yeniden değerlendirilecektir.

---

## InvalidToolError

Registry'nin yalnızca `BaseTool` kabul etmesi gerektiği zaten contract ve type sistemi ile sınırlandırılmıştır.

İlk sürümde bunun için ayrıca custom exception oluşturulmayacaktır.

---

# 10. Exception Kullanım Kuralları

Exception yalnızca aşağıdaki durumlarda kullanılmalıdır:

```text
Framework kontratı bozuldu
          veya
Framework bileşeni beklenmeyen şekilde başarısız oldu
```

Tool'un normal operasyon sırasında karşılaştığı beklenen hatalar exception yerine `ToolResult` ile temsil edilmelidir.

---

# 11. Sorumlulukları

`exceptions.py`:

- Framework exception sınıflarını tanımlamak.
- Exception isimlerini merkezi olarak standartlaştırmak.
- Farklı bileşenlerde kullanılan framework seviyesindeki hata türlerini ortak bir yapı altında tutmak.

---

# 12. Sorumlu Olmadığı İşler

`exceptions.py`;

- Exception fırlatmaz.
- Exception yakalamaz.
- Error handling yapmaz.
- Loglama yapmaz.
- Tool çalıştırmaz.
- LLM çağırmaz.
- Context değiştirmez.
- ToolResult oluşturmaz.

Exception'ların ne zaman fırlatılacağı ilgili bileşenlerin sorumluluğundadır.

---

# 13. Bağımlılıklar

`exceptions.py` mümkün olduğunca bağımsız tutulacaktır.

Framework model veya Service sınıflarına bağımlı olmayacaktır.

İlk sürümde standart Python `Exception` sınıfı yeterlidir.

---

# 14. Tasarım Kararları

- Exception sınıfları `core/exceptions.py` içerisinde merkezi olarak tanımlanacaktır.
- Exception sınıfları mümkün olduğunca basit olacaktır.
- İlk sürümde özel constructor veya karmaşık metadata yapıları kullanılmayacaktır.
- Exception sınıfları framework modellerine bağımlı olmayacaktır.
- Tool operasyon hataları mümkün olduğunca `ToolResult` ile temsil edilecektir.
- Sadece framework seviyesinde anlamlı hatalar custom exception olacaktır.
- YAGNI prensibi nedeniyle gereksiz exception sınıfları oluşturulmayacaktır.

---

# 15. Alternatif Tasarımlar

## Her Tool hatasının exception olması

**Reddedildi.**

Sebep;

ToolResult zaten başarılı ve başarısız Tool sonuçlarını standartlaştırmaktadır.

Her Tool hatasının exception olması Orchestrator'ın gereksiz şekilde try/except blokları ile doldurulmasına neden olur.

---

## Her Service için ayrı exception hiyerarşisi oluşturulması

**Reddedildi.**

Sebep;

İlk sürüm için gereksiz karmaşıklık oluşturur.

Şimdilik yalnızca LLM iletişiminde ortak bir `LLMServiceError` yeterlidir.

---

## Exception'ların ToolResult'a dönüştürülmesi

**İlk sürümde tercih edilmedi.**

Sebep;

Framework seviyesindeki exception'lar ile Tool operasyon sonuçlarının birbirinden ayrılması istenmektedir.

ToolResult yalnızca Tool çalıştırmasının sonucunu temsil eder.

---

# 16. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde gerçek bir ihtiyaç oluştuğunda:

- Service-specific exceptions
- Retryable exceptions
- Authentication exceptions
- Rate limit exceptions
- Timeout exceptions
- Error codes
- Structured error metadata

gibi özellikler eklenebilir.

Bunlar ilk sürümde bulunmayacaktır.

---

# 17. Implementasyon Notları

- `core/exceptions.py` içerisinde ilk sürümde dört custom exception bulunacaktır:
  - `ToolNotFoundError`
  - `DuplicateToolError`
  - `InvalidBrainResponseError`
  - `LLMServiceError`
- `ToolNotFoundError`, `Registry` tarafından fırlatılacaktır.
- `DuplicateToolError`, `Registry` tarafından fırlatılacaktır.
- `InvalidBrainResponseError`, `Brain` tarafından fırlatılacaktır.
- `LLMServiceError`, `LLMService` tarafından fırlatılacaktır.
- PDF, embedding veya vector store gibi Tool operasyon hataları ilk sürümde mümkün olduğunca `ToolResult(success=False, error=...)` ile temsil edilecektir.
- Exception sınıfları doğrudan standart Python `Exception` sınıfından türetilecektir.

# ============================================================================

# 28. SCHEMAS SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik        | Değer                       |
| -------------- | --------------------------- |
| Katman         | Models                      |
| Dosya          | `models/schemas.py`         |
| Public Classes | `AskRequest`, `AskResponse` |
| Oluşturan      | API                         |
| Okuyan         | API                         |
| Yaşam Süresi   | Tek Request                 |
| İş Mantığı     | İçermez                     |

---

# 1. Amacı

`schemas.py`, API katmanının dış dünya ile iletişiminde kullandığı request ve response veri modellerini tanımlar.

Bu modeller, API'ye gelen verinin beklenen formatını ve API'den dönen verinin yapısını belirler.

`schemas.py` framework içerisindeki `Context`, `BrainResponse`, `ToolResult` veya `AgentResponse` modellerinin yerine geçmez.

---

# 2. Neden Var?

API'nin dış dünyaya sunduğu veri kontratının framework içerisinde kullanılan veri modellerinden ayrılması istenir.

Bu ayrım sayesinde;

- API request formatı değiştirilebilir.
- API response formatı değiştirilebilir.
- Framework içerisindeki modeller API formatına bağımlı hale gelmez.
- API ve iç mimari arasındaki coupling azaltılır.

API'nin temel görevi HTTP katmanını yönetmektir. Framework'ün iç iş akışı ise Orchestrator tarafından yönetilir.

---

# 3. Sistemdeki Konumu

```text
HTTP Request
      │
      ├───────────────┐
      │               │
      ▼               ▼
 AskRequest       UploadFile
      │               │
      └───────┬───────┘
              ▼
             API
              │
              ▼
           Context
              │
              ▼
        Orchestrator
              │
              ▼
        AgentResponse
              │
              ▼
         AskResponse
              │
              ▼
        HTTP Response
```

PDF dosyası `AskRequest` içerisinde taşınmaz.

PDF dosyası API tarafından `UploadFile` olarak alınır.

---

# 4. Public API

`schemas.py` içerisinde iki public model bulunacaktır:

```python
class AskRequest(BaseModel):
    message: str
```

ve:

```python
class AskResponse(BaseModel):
    response: str
```

---

# 5. AskRequest

## 5.1 Amacı

`AskRequest`, kullanıcının API'ye gönderdiği metinsel isteği temsil eder.

---

## 5.2 Veri Yapısı

```python
class AskRequest(BaseModel):
    message: str
```

---

## 5.3 Alan Açıklaması

### message

Kullanıcının sisteme gönderdiği doğal dil isteğidir.

Örnek:

```text
"Bu PDF'yi 10 maddede özetle."
```

veya PDF gerektirmeyen:

```text
"Retrieval Augmented Generation nedir?"
```

---

## 5.4 PDF'nin AskRequest İçerisinde Bulunmaması

PDF dosyası `AskRequest` içerisine eklenmeyecektir.

PDF HTTP request içerisinde ayrı bir dosya alanı olarak `UploadFile` şeklinde alınacaktır.

Bunun sonucunda request mantıksal olarak:

```text
message
+
PDF file (optional)
```

şeklindedir.

---

## 5.5 Neden PDF Ayrı?

PDF binary dosyadır.

Bu nedenle PDF'yi JSON içerisine;

- Base64 olarak koymak
- String olarak taşımak
- Path olarak göndermek

tercih edilmeyecektir.

HTTP API dosya yükleme mekanizması kullanılacaktır.

---

# 6. AskResponse

## 6.1 Amacı

`AskResponse`, API'nin kullanıcıya döndüreceği nihai HTTP response modelidir.

---

## 6.2 Veri Yapısı

```python
class AskResponse(BaseModel):
    response: str
```

---

## 6.3 Alan Açıklaması

### response

Kullanıcıya gösterilecek nihai metin cevabıdır.

Örnek:

```json
{
  "response": "Retrieval Augmented Generation, bir LLM'in..."
}
```

---

# 7. AgentResponse ile İlişkisi

`AgentResponse` framework içerisindeki nihai cevap modelidir.

`AskResponse` ise API'nin dış dünyaya sunduğu response modelidir.

Akış:

```text
Orchestrator
      │
      ▼
AgentResponse
      │
      ▼
API
      │
      ▼
AskResponse
      │
      ▼
HTTP JSON
```

İlk sürümde her iki modelde de yalnızca:

```python
response: str
```

alanı bulunabilir.

Buna rağmen iki model ayrı tutulacaktır.

---

# 8. Context ile İlişkisi

API request'i doğrudan `Context` olarak kullanılmayacaktır.

API gelen request'ten gerekli bilgileri alarak `Context` oluşturacaktır.

Örneğin:

```text
AskRequest.message
        │
        ▼
Context.user_input

UploadFile
        │
        ▼
Kaydedilmiş PDF path
        │
        ▼
Context.pdf_path
```

Context içerisinde `tool_result` başlangıçta `None` olacaktır.

---

# 9. PDF Dosyası ve pdf_path İlişkisi

Kullanıcı API'ye:

```text
pdf_path
```

göndermeyecektir.

PDF dosyasının sistem üzerindeki yolu API tarafından oluşturulacaktır.

Akış:

```text
User PDF
   │
   ▼
API
   │
   ▼
PDF kaydedilir
   │
   ▼
Server-side path
   │
   ▼
Context.pdf_path
```

Bu sayede kullanıcı sunucunun iç dosya yapısını bilmek zorunda kalmaz.

---

# 10. Girdi Formatı

API için mantıksal input:

```text
message: str
file: optional PDF file
```

`message` değeri `AskRequest` üzerinden modellenir.

`file` değeri ise endpoint tarafından `UploadFile` olarak alınır.

---

# 11. Çıktı Formatı

API'nin başarılı response'u:

```python
AskResponse(
    response="..."
)
```

şeklinde olacaktır.

HTTP üzerinden JSON olarak döndürülür.

Örnek:

```json
{
  "response": "..."
}
```

---

# 12. Validation Kuralları

## AskRequest

- `message` zorunludur.
- `message` boş olmamalıdır.
- Yalnızca whitespace içeren mesajlar geçerli kabul edilmemelidir.
- Veri tipi `str` olmalıdır.

## AskResponse

- `response` zorunludur.
- `response` `str` olmalıdır.

PDF için temel dosya validation'ı API katmanında yapılacaktır.

PDF'nin gerçekten okunabilir olup olmadığının kontrolü PDF processing pipeline'ının sorumluluğundadır.

---

# 13. Hata Response Modeli

İlk sürümde ayrıca:

```python
ErrorResponse
```

isimli bir schema oluşturulmayacaktır.

Başarısız HTTP isteklerinde uygun HTTP status code kullanılacaktır.

Örneğin:

```text
400 → Geçersiz Request
404 → Gerekli kaynak bulunamadı
500 → Beklenmeyen Server Hatası
```

Kesin status code mapping'i `endpoints.py` specification'ında belirlenecektir.

---

# 14. ToolResult ile İlişkisi

`ToolResult`, Tool ile Orchestrator arasındaki internal communication modelidir.

Örneğin:

```python
ToolResult(
    success=False,
    error="PDF okunamadı."
)
```

API response modeli değildir.

Bu nedenle `ToolResult` doğrudan `AskResponse` olarak döndürülmeyecektir.

Akış:

```text
Tool
  ↓
ToolResult
  ↓
Orchestrator
  ↓
AgentResponse
  ↓
API
  ↓
AskResponse
```

---

# 15. Sorumlulukları

`schemas.py`;

- API request modelini tanımlamak.
- API response modelini tanımlamak.
- API veri kontratını standartlaştırmak.
- Request ve response validation kurallarını belirlemek.

---

# 16. Sorumlu Olmadığı İşler

`schemas.py`;

- HTTP endpoint oluşturmaz.
- PDF dosyası kaydetmez.
- Context oluşturmaz.
- Orchestrator çalıştırmaz.
- Brain çalıştırmaz.
- Tool çalıştırmaz.
- Service çağırmaz.
- LLM çağırmaz.
- Error handling yapmaz.
- İş akışını yönetmez.

---

# 17. Bağımlılıklar

`schemas.py` yalnızca Pydantic'e bağımlı olacaktır.

Framework içerisindeki;

- Brain
- Orchestrator
- Registry
- Tool
- Service
- Context
- ToolResult
- AgentResponse

gibi bileşenleri doğrudan kullanmayacaktır.

---

# 18. Tasarım Kararları

- `AskRequest` ve `AskResponse` Pydantic `BaseModel` kullanacaktır.
- PDF dosyası `AskRequest` içerisinde tutulmayacaktır.
- PDF endpoint tarafından `UploadFile` olarak alınacaktır.
- Kullanıcının `pdf_path` göndermesine izin verilmeyecektir.
- API, yüklenen PDF için server-side path oluşturacaktır.
- `AskRequest.message`, `Context.user_input` alanına dönüştürülecektir.
- `AgentResponse` ile `AskResponse` ayrı modeller olarak tutulacaktır.
- İlk sürümde `AskResponse` yalnızca `response: str` alanı içerecektir.
- İlk sürümde ayrı bir `ErrorResponse` modeli oluşturulmayacaktır.
- Hata yönetimi HTTP status code üzerinden gerçekleştirilecektir.
- Schema modelleri iş mantığı içermeyecektir.

---

# 19. Alternatif Tasarımlar

## PDF'nin JSON içerisinde Base64 olarak gönderilmesi

**Reddedildi.**

Sebep;

Binary PDF verisini JSON içerisinde taşımak request yapısını gereksiz şekilde büyütür ve standart dosya upload mekanizmasına göre daha karmaşık hale getirir.

---

## Kullanıcının pdf_path göndermesi

**Reddedildi.**

Sebep;

`pdf_path` sunucu tarafındaki dosya sistemine ait internal bir bilgidir.

Kullanıcının sistemin internal dosya yapısını bilmesine gerek yoktur.

---

## PDF'nin AskRequest modelinin alanı olması

**Reddedildi.**

Sebep;

Pydantic request modelinin metinsel API verisini temsil etmesi, binary dosya upload işleminin ise FastAPI endpoint katmanında yönetilmesi daha uygundur.

---

## AgentResponse'un doğrudan API response olarak kullanılması

**Reddedildi.**

Sebep;

Framework içindeki veri modeli ile dış API kontratının birbirine bağlanması coupling'i artırır.

API response modeli bağımsız tutulmalıdır.

---

## ToolResult'un doğrudan API'ye döndürülmesi

**Reddedildi.**

Sebep;

`ToolResult`, Tool ile Orchestrator arasındaki internal communication modelidir.

Kullanıcıya sunulan response modeli değildir.

---

## ErrorResponse oluşturulması

**İlk sürümde tercih edilmedi.**

Sebep;

İlk sürümde API hata davranışını standart HTTP status code'ları ile yönetmek yeterlidir.

Response formatı gereksiz şekilde büyütülmeyecektir.

---

# 20. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda:

- `session_id`
- `request_id`
- Streaming response
- Response metadata
- Citation information
- Structured response
- ErrorResponse
- Dosya metadata alanları

gibi alanlar eklenebilir.

Bu alanlar ilk sürümde bulunmayacaktır.

---

# 21. Implementasyon Notları

- `models/schemas.py` içerisinde `AskRequest` ve `AskResponse` tanımlanacaktır.
- `AskRequest.message`, API tarafından `Context.user_input` alanına aktarılacaktır.
- PDF `UploadFile` olarak endpoint tarafından alınacaktır.
- Yüklenen PDF API tarafından uygun bir server-side path'e kaydedilecektir.
- Oluşturulan path `Context.pdf_path` alanına aktarılacaktır.
- `AskResponse`, Orchestrator tarafından oluşturulan `AgentResponse` temel alınarak API tarafından üretilecektir.
- `ToolResult` hiçbir zaman doğrudan API response olarak kullanılmayacaktır.
- Schema modelleri yalnızca veri doğrulama ve veri kontratı amacıyla kullanılacaktır.

# ============================================================================

# 29. API ENDPOINTS SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik         | Değer                                |
| --------------- | ------------------------------------ |
| Katman          | API                                  |
| Dosya           | `api/endpoints.py`                   |
| Public Endpoint | `POST /ask`                          |
| Kullanan        | HTTP Client                          |
| Çağırdığı       | `Orchestrator`                       |
| Girdi           | `AskRequest` + Optional `UploadFile` |
| Çıktı           | `AskResponse`                        |
| İş Mantığı      | İçermez                              |

---

# 1. Amacı

`endpoints.py`, framework'ün HTTP API katmanını tanımlar.

Görevi;

- HTTP request almak.
- Request verilerini doğrulamak.
- Opsiyonel PDF dosyasını almak.
- PDF'yi geçici olarak kaydetmek.
- `Context` oluşturmak.
- `Orchestrator`'ı çağırmak.
- `AgentResponse` nesnesini API response formatına dönüştürmek.
- HTTP response döndürmektir.

API katmanı framework'ün iş akışını yönetmez.

---

# 2. Neden Var?

API katmanının Brain, Tool veya Service mantığını doğrudan yönetmesi katmanlar arasındaki sorumlulukların karışmasına neden olur.

Bu nedenle HTTP ile ilgili işlemler `endpoints.py` içerisinde tutulacaktır.

İş akışı ise `Orchestrator` tarafından yönetilecektir.

---

# 3. Sistemdeki Konumu

```text
HTTP Request
      │
      ▼
API Endpoint
      │
      ├──────────────┐
      │              │
      ▼              ▼
 AskRequest      UploadFile
      │              │
      └───────┬──────┘
              ▼
       Temporary PDF
              │
              ▼
          Context
              │
              ▼
        Orchestrator
              │
              ▼
        AgentResponse
              │
              ▼
         AskResponse
              │
              ▼
       HTTP Response
```

API yalnızca HTTP katmanını yönetir.

---

# 4. Public Endpoint

İlk sürümde tek bir endpoint bulunacaktır:

```text
POST /ask
```

Bu endpoint hem PDF içeren hem de PDF içermeyen kullanıcı isteklerini kabul edecektir.

---

## 4.1 Geliştirme Arayüzü

İlk sürümde kullanıcı deneyimini kolaylaştırmak için uygulamanın kök adresinde (`GET /`) statik bir web arayüzü sunulacaktır.

Bu arayüz yalnızca `POST /ask` endpoint'ine `multipart/form-data` isteği gönderir; Agent, Tool veya iş mantığı içermez. HTML, CSS ve JavaScript dosyaları `static/` klasöründe tutulur ve `main.py` tarafından `/static` adresine bağlanır.

`GET /`, Agent API kontratının yerine geçmez; programatik istemciler için public işlevsel endpoint hâlâ `POST /ask` endpoint'idir.

---

# 5. Request Formatı

Endpoint `multipart/form-data` kabul edecektir.

Mantıksal request yapısı:

```text
message = "Bu PDF'yi 10 maddede özetle."
file = paper.pdf
```

PDF gerektirmeyen bir istek:

```text
message = "Retrieval Augmented Generation nedir?"
file = None
```

---

# 6. Request Alanları

## message

Kullanıcının doğal dildeki isteğidir.

`AskRequest.message` modeli ile doğrulanır.

Zorunludur.

Boş veya yalnızca whitespace içeren değerler kabul edilmez.

---

## file

Kullanıcının yüklediği PDF dosyasıdır.

Opsiyoneldir.

Endpoint tarafından `UploadFile` olarak alınır.

PDF dosyası `AskRequest` modelinin bir alanı değildir.

---

# 7. PDF Upload Kararı

PDF request içerisinde ayrı bir dosya alanı olarak alınacaktır.

PDF aşağıdaki yöntemlerle gönderilmeyecektir:

```text
Base64
JSON string
server-side pdf_path
```

PDF doğrudan multipart file upload olarak alınacaktır.

---

# 8. PDF Path Yönetimi

Kullanıcı `pdf_path` göndermeyecektir.

API yüklenen PDF'yi geçici olarak kaydedecek ve oluşan server-side path'i `Context.pdf_path` alanına aktaracaktır.

Akış:

```text
UploadFile
    │
    ▼
Temporary File
    │
    ▼
Server-side Path
    │
    ▼
Context.pdf_path
```

`pdf_path` yalnızca framework içerisindeki internal path bilgisidir.

---

# 9. Temporary File Yönetimi

İlk sürümde yüklenen PDF kalıcı olarak saklanmayacaktır.

PDF geçici bir dosyaya kaydedilecektir.

Yaşam döngüsü:

```text
Request Start
     │
     ▼
PDF Temporary File
     │
     ▼
Context
     │
     ▼
Orchestrator
     │
     ▼
Response
     │
     ▼
Temporary File Cleanup
```

Temizlik işlemi request başarılı veya başarısız olsa da gerçekleştirilmelidir.

Bu nedenle cleanup işlemi `finally` mantığıyla garanti edilmelidir.

---

# 10. Temporary File Name

Kullanıcının gönderdiği filename doğrudan dosya yolu olarak kullanılmayacaktır.

Temporary dosya için UUID tabanlı benzersiz bir isim oluşturulacaktır.

Örneğin:

```text
c8e1c1a4-....pdf
```

şeklinde.

Amaç:

- Aynı isimli dosyaların çakışmasını önlemek.
- Kullanıcı tarafından sağlanan filename'e güvenmemek.
- Temporary storage yapısını daha güvenli hale getirmek.

---

# 11. PDF Validation

Endpoint seviyesinde ilk temel kontrol PDF dosyasının beklenen dosya türünde olup olmadığını kontrol etmektir.

İlk sürümde:

```text
application/pdf
```

content type'ı beklenir.

PDF değilse request reddedilir.

Endpoint PDF'nin içeriğini parse etmeye çalışmaz.

PDF'nin gerçekten okunabilir olup olmadığını `PDFLoader` belirler.

---

# 12. Dosya Boyutu Validation

İlk sürümde endpoint seviyesinde özel bir maksimum PDF boyutu configuration'ı bulunmayacaktır.

Bu nedenle:

```text
MAX_PDF_SIZE
```

ilk sürümde kullanılmayacaktır.

Gerçek bir ihtiyaç ortaya çıkarsa Settings üzerinden eklenebilir.

---

# 13. Context Oluşturma

Endpoint request'ten Context oluşturur.

Örnek:

```python
Context(
    user_input=request.message,
    pdf_path=pdf_path
)
```

PDF yoksa:

```python
Context(
    user_input=request.message,
    pdf_path=None
)
```

`tool_result` başlangıçta `None` olacaktır.

Endpoint Context oluşturduktan sonra Context üzerinde değişiklik yapmayacaktır.

---

# 14. Orchestrator Çağrısı

Endpoint framework içerisindeki iş akışını kendisi yönetmez.

Context oluşturulduktan sonra Orchestrator çağrılır.

Akış:

```text
Endpoint
   │
   ▼
Context
   │
   ▼
Orchestrator
```

Endpoint doğrudan aşağıdaki bileşenleri çağırmaz:

```text
Brain
Registry
Tool
LLMService
EmbeddingService
VectorStore
PDFLoader
```

---

# 15. AgentResponse İşleme

Orchestrator tarafından:

```python
AgentResponse
```

döndürülür.

Endpoint bunu API response modeline dönüştürür:

```python
AskResponse(
    response=agent_response.response
)
```

Akış:

```text
Orchestrator
      │
      ▼
AgentResponse
      │
      ▼
AskResponse
      │
      ▼
HTTP JSON
```

---

# 16. Başarılı Response

Başarılı bir request:

```text
HTTP 200 OK
```

ile sonuçlanır.

Response body:

```json
{
  "response": "..."
}
```

şeklindedir.

İlk sürümde ayrıca:

```text
success: true
```

alanı eklenmeyecektir.

HTTP status code başarılı sonucu zaten ifade etmektedir.

---

# 17. Error Response

İlk sürümde ayrı bir `ErrorResponse` schema modeli kullanılmayacaktır.

API uygun HTTP status code kullanacaktır.

---

# 18. Validation Hataları

Request Pydantic/FastAPI validation kurallarına uymuyorsa:

```text
422 Unprocessable Entity
```

kullanılacaktır.

Örneğin:

- `message` alanının bulunmaması.
- `message` tipinin yanlış olması.
- Geçersiz request formatı.

---

# 19. Geçersiz PDF Upload

Upload edilen dosya PDF değilse:

```text
400 Bad Request
```

döndürülecektir.

Endpoint dosya tipini temel seviyede doğrular.

---

# 20. Tool Operasyon Hataları

Tool içerisinde beklenen bir işlem hatası meydana geldiğinde Tool:

```python
ToolResult(
    success=False,
    error="..."
)
```

döndürür.

Bu hata doğrudan endpoint tarafından üretilmez.

Orchestrator bu sonucu işler ve kendi response akışına göre `AgentResponse` üretir.

Endpoint `ToolResult` modelini doğrudan HTTP response olarak döndürmez.

---

# 21. Framework Exception'ları

Framework seviyesinde meydana gelen exception'lar uygun HTTP server error olarak ele alınacaktır.

Örneğin:

```text
ToolNotFoundError
DuplicateToolError
InvalidBrainResponseError
```

için:

```text
500 Internal Server Error
```

kullanılacaktır.

Internal exception detayları doğrudan kullanıcıya döndürülmemelidir.

---

# 22. LLMServiceError

`LLMService` upstream LLM sağlayıcısı ile iletişim kurarken başarısız olursa:

```text
502 Bad Gateway
```

kullanılacaktır.

Sebep;

API çalışmaktadır ancak bağımlı olduğu upstream LLM servisi beklenen cevabı üretememiştir.

Internal provider detayları doğrudan kullanıcıya döndürülmemelidir.

---

# 23. InvalidBrainResponseError

LLM tarafından döndürülen yapı `BrainResponse` kontratına uymuyorsa:

```text
500 Internal Server Error
```

kullanılacaktır.

Kullanıcıya internal parsing veya validation detayları gösterilmemelidir.

---

# 24. ToolResult'ın API'ye Çıkmaması

`ToolResult`, Tool ile Orchestrator arasındaki internal communication modelidir.

Aşağıdaki akış kullanılmayacaktır:

```text
Tool
  ↓
ToolResult
  ↓
HTTP Response
```

Doğru akış:

```text
Tool
  ↓
ToolResult
  ↓
Orchestrator
  ↓
AgentResponse
  ↓
API
  ↓
AskResponse
  ↓
HTTP Response
```

---

# 25. Sorumlulukları

`endpoints.py`;

- HTTP endpoint tanımlamak.
- HTTP request almak.
- Request validation sürecini yönetmek.
- Upload edilen PDF'yi geçici olarak kaydetmek.
- Temporary file path oluşturmak.
- `Context` oluşturmak.
- Orchestrator'ı çağırmak.
- `AgentResponse` nesnesini `AskResponse` formatına dönüştürmek.
- HTTP response döndürmek.
- Temporary dosyaları temizlemek.

---

# 26. Sorumlu Olmadığı İşler

`endpoints.py`;

- Brain çalıştırmaz.
- Tool seçmez.
- Registry kullanmaz.
- Tool çalıştırmaz.
- LLMService çağırmaz.
- EmbeddingService çağırmaz.
- VectorStore kullanmaz.
- PDF okumaz.
- Chunk oluşturmaz.
- Embedding üretmez.
- Prompt oluşturmaz.
- İş akışını yönetmez.
- Context'i Orchestrator sonrasında güncellemez.

---

# 27. Bağımlılıklar

`endpoints.py` aşağıdaki bileşenleri kullanır:

- FastAPI
- `AskRequest`
- `AskResponse`
- `Context`
- `Orchestrator`
- `AgentResponse`

Upload işlemi için FastAPI `UploadFile` kullanılır.

---

# 28. Yaşam Döngüsü

1. HTTP request gelir.
2. `message` doğrulanır.
3. PDF varsa dosya tipi kontrol edilir.
4. PDF geçici dosyaya kaydedilir.
5. `Context` oluşturulur.
6. Orchestrator çağrılır.
7. Orchestrator `AgentResponse` döndürür.
8. `AgentResponse`, `AskResponse` modeline dönüştürülür.
9. HTTP response döndürülür.
10. Temporary PDF silinir.

---

# 29. Tasarım Kararları

- İlk sürümde yalnızca `POST /ask` endpoint'i bulunacaktır.
- Endpoint `multipart/form-data` kabul edecektir.
- `message` zorunludur.
- PDF opsiyoneldir.
- PDF `UploadFile` olarak alınacaktır.
- PDF JSON veya Base64 olarak taşınmayacaktır.
- Kullanıcı `pdf_path` gönderemeyecektir.
- PDF server-side temporary file olarak kaydedilecektir.
- Temporary dosya adı UUID tabanlı olacaktır.
- Temporary dosya request sonunda silinecektir.
- Endpoint Context'i yalnızca oluşturacaktır.
- İş akışı Orchestrator tarafından yönetilecektir.
- Endpoint doğrudan Brain, Registry, Tool veya Service çağırmayacaktır.
- Başarılı response `200 OK` olacaktır.
- Validation hataları `422` olacaktır.
- Geçersiz PDF upload `400` olacaktır.
- Framework exception'ları `500` olarak ele alınacaktır.
- `LLMServiceError` `502` olarak ele alınacaktır.
- `AgentResponse` API'de `AskResponse` modeline dönüştürülecektir.
- ToolResult doğrudan API response olarak kullanılmayacaktır.

---

# 30. Alternatif Tasarımlar

## Ayrı `/upload` ve `/ask` endpoint'leri

**Reddedildi.**

Sebep;

İlk sürümde PDF'nin request süresince kullanılması yeterlidir.

Ayrı upload endpoint'i eklemek dosya ID'si ve state yönetimi gibi ek karmaşıklık oluşturur.

---

## PDF'nin kalıcı olarak saklanması

**İlk sürümde tercih edilmedi.**

Sebep;

İlk sürümde kullanıcı PDF'lerini kalıcı olarak saklama ihtiyacı bulunmamaktadır.

Memory veya persistent file management sistemi henüz framework'ün parçası değildir.

---

## PDF'nin Base64 olarak gönderilmesi

**Reddedildi.**

Sebep;

Binary dosyanın JSON içerisine taşınması request boyutunu ve uygulama karmaşıklığını artırır.

Multipart upload daha doğrudan bir çözümdür.

---

## Endpoint'in doğrudan Brain çağırması

**Reddedildi.**

Sebep;

API HTTP katmanından sorumludur.

Framework iş akışı Orchestrator tarafından yönetilmelidir.

---

## Endpoint'in doğrudan Tool çalıştırması

**Reddedildi.**

Sebep;

Tool seçimi ve çalışma akışı endpoint'in sorumluluğu değildir.

---

## ToolResult'ın doğrudan HTTP response olarak döndürülmesi

**Reddedildi.**

Sebep;

ToolResult internal Tool-Orchestrator communication modelidir.

API response modeli değildir.

---

# 31. Gelecekte Genişletme Noktaları

İhtiyaç oluştuğunda:

- Ayrı file upload endpoint'i
- Kalıcı file storage
- Maximum PDF size
- Authentication
- Authorization
- Rate limiting
- Request ID
- Session ID
- Streaming response
- Health check endpoint'i
- Daha ayrıntılı HTTP error schema'ları

eklenebilir.

Bu özellikler ilk sürümde bulunmayacaktır.

---

# 32. Implementasyon Notları

- Endpoint router `api/endpoints.py` içerisinde tanımlanacaktır.
- Endpoint `POST /ask` olarak oluşturulacaktır.
- Request `multipart/form-data` olacaktır.
- `message`, `AskRequest` üzerinden doğrulanacaktır.
- PDF opsiyonel `UploadFile` olarak alınacaktır.
- PDF dosyası request süresince kullanılmak üzere temporary bir dosyaya kaydedilecektir.
- Temporary dosya adı UUID ile oluşturulacaktır.
- Context, `user_input` ve `pdf_path` kullanılarak API tarafından oluşturulacaktır.
- Context'in `tool_result` alanı başlangıçta `None` olacaktır.
- Orchestrator dependency injection ile endpoint'e sağlanacaktır.
- Router, `create_router(orchestrator)` factory fonksiyonu ile oluşturulacaktır.
- Endpoint yalnızca Orchestrator'ı çağıracaktır.
- Orchestrator'dan gelen `AgentResponse`, `AskResponse`'a dönüştürülecektir.
- Temporary dosya başarılı veya başarısız tüm request'lerde temizlenecektir.
- Internal exception detayları kullanıcıya doğrudan döndürülmeyecektir.

# ============================================================================

# 30. MAIN SPECIFICATION

# ============================================================================

## Tasarım Özeti

| Özellik            | Değer                          |
| ------------------ | ------------------------------ |
| Katman             | Application / Composition Root |
| Dosya              | `main.py`                      |
| Public Application | `FastAPI` instance             |
| Oluşturan          | `main.py`                      |
| Başlatan           | Application Runtime            |
| Yaşam Süresi       | Uygulama Süresi Boyunca        |
| İş Mantığı         | İçermez                        |

---

# 1. Amacı

`main.py`, uygulamanın başlangıç noktası ve composition root'udur.

Görevi framework içerisindeki bileşenleri oluşturmak, gerekli dependency'leri birbirine aktarmak ve API uygulamasını başlatılabilir hale getirmektir.

`main.py` içerisinde business logic bulunmaz.

---

# 2. Neden Var?

Framework içerisinde birçok bileşen birbirine dependency olarak bağlanmaktadır.

Örneğin;

```text
Settings
    ↓
LLMService
    ↓
Brain
    ↓
Orchestrator
    ↓
API
```

Bu dependency'lerin farklı dosyalarda oluşturulması;

- Nesnelerin yaşam sürelerinin kontrol edilmesini zorlaştırır.
- Dependency wiring işlemlerini dağıtır.
- Uygulama başlangıcını belirsiz hale getirir.

Bu nedenle bütün uygulama bileşenlerinin oluşturulması ve birbirine bağlanması `main.py` içerisinde merkezi olarak gerçekleştirilecektir.

---

# 3. Sistemdeki Konumu

```text
                         main.py
                            │
             ┌──────────────┼──────────────┐
             │              │              │
             ▼              ▼              ▼
          Settings       Services         Tools
                           │              │
             ┌─────────────┼───────┐      │
             ▼             ▼       ▼      ▼
         LLMService   Embedding   PDF    Registry
                       Service   Loader      │
                             │      │        │
                             └──┬───┘        │
                                ▼            │
                           Tool Dependencies
                                             │
                                             ▼
                                           Brain
                                             │
                                             ▼
                                        Orchestrator
                                             │
                                             ▼
                                        FastAPI App
```

`main.py` yalnızca bu bileşenleri oluşturur ve birbirine bağlar.

---

# 4. Oluşturulacak Bileşenler

İlk sürümde `main.py` aşağıdaki bileşenlerin instance'larını oluşturacaktır:

```text
Settings
LLMService
EmbeddingService
PDFLoader

PDFQATool
DocumentAnalysisTool

Registry
Brain
Orchestrator

FastAPI
```

---

# 5. Oluşturma Sırası

Dependency'lerin hazır olabilmesi için instance'lar mantıksal bağımlılık sırasına göre oluşturulacaktır.

### Adım 1

Settings oluşturulur.

```python
settings = Settings()
```

---

### Adım 2

Temel Service bileşenleri oluşturulur.

```text
LLMService
EmbeddingService
PDFLoader
```

Bu Service'lere gerekli configuration değerleri Settings üzerinden sağlanır.

---

### Adım 3

Tool'lar oluşturulur.

```text
PDFQATool
DocumentAnalysisTool
```

Tool'lar ihtiyaç duydukları Service dependency'lerini constructor üzerinden alır.

---

### Adım 4

Registry oluşturulur.

Tool'lar Registry'ye kaydedilir.

```text
Registry
   │
   ├── pdf_qa
   └── document_analysis
```

---

### Adım 5

Brain oluşturulur.

Brain'e ihtiyaç duyduğu dependency'ler aktarılır.

```text
Brain
 ├── Registry
 ├── LLMService
 └── Prompt Module
```

---

### Adım 6

Orchestrator oluşturulur.

Orchestrator'a ihtiyaç duyduğu Brain ve Registry dependency'leri aktarılır.

```text
Orchestrator
 ├── Brain
 └── Registry
```

---

### Adım 7

FastAPI application oluşturulur.

---

### Adım 8

API router'ları application'a bağlanır.

```text
FastAPI
   │
   ▼
api.endpoints
```

---

# 6. Dependency Injection

`main.py` dependency'lerin merkezi olarak oluşturulduğu composition root olacaktır.

Dependency'ler mümkün olduğunca constructor üzerinden aktarılmalıdır.

Örneğin:

```text
Settings
   ↓
LLMService
   ↓
Brain
```

ve:

```text
Settings
   ↓
EmbeddingService
   ↓
PDFQATool
```

şeklinde dependency graph oluşturulur.

Bileşenlerin kendi dependency'lerini global olarak oluşturmalarına izin verilmez.

---

# 7. Settings Yaşam Süresi

`Settings` uygulama başlangıcında bir kez oluşturulacaktır.

```text
Application Start
       │
       ▼
    Settings
       │
       └───────────────→ Uygulama boyunca kullanılır
```

Aynı application instance içerisinde tekrar tekrar yeni Settings nesnesi oluşturulmayacaktır.

---

# 8. Service Yaşam Süreleri

İlk sürümde aşağıdaki Service'ler uygulama boyunca tek instance olarak kullanılacaktır:

```text
LLMService
EmbeddingService
PDFLoader
```

VectorStore bu listede yer almaz. FAISS indexi ve chunk eşleşmeleri request'e özgü olduğundan, PDFQATool tarafından her execute çağrısında yeni bir VectorStore oluşturulur.

Amaç;

- Gereksiz instance üretimini önlemek.
- Configuration'ın merkezi kalmasını sağlamak.
- Service yaşam sürelerini uygulama seviyesinde kontrol etmektir.

---

# 9. Tool Yaşam Süreleri

İlk sürümde Tool instance'ları uygulama başlangıcında oluşturulacaktır.

```text
PDFQATool
DocumentAnalysisTool
```

Bu instance'lar Registry içerisinde saklanacaktır.

Request başına yeni Tool instance'ı oluşturulmayacaktır.

---

# 10. Registry Yönetimi

Registry uygulama başlangıcında bir kez oluşturulacaktır.

Tool'lar uygulama başlangıcında Registry'ye kaydedilecektir.

Örnek:

```python
registry.register(pdf_qa_tool)
registry.register(document_analysis_tool)
```

Request sırasında yeni Tool kaydı yapılmayacaktır.

---

# 11. Brain Yaşam Süresi

Brain uygulama boyunca tek instance olarak kullanılacaktır.

Brain stateless olarak tasarlanmıştır.

Bu nedenle request başına yeni Brain instance'ı oluşturulmasına gerek yoktur.

---

# 12. Orchestrator Yaşam Süresi

Orchestrator uygulama boyunca tek instance olarak kullanılacaktır.

Request başına yeni Orchestrator oluşturulmayacaktır.

Orchestrator request sırasında verilen `Context` üzerinden işlemleri yürütür.

---

# 13. FastAPI Application

`main.py` bir FastAPI application instance'ı oluşturacaktır.

Örneğin:

```python
app = FastAPI(...)
```

Bu instance uygulamanın HTTP giriş noktasıdır.

---

# 14. Router Bağlantısı

API endpoint'leri `api/endpoints.py` içerisinde tanımlanır.

`main.py`, Orchestrator'ı `create_router(orchestrator)` fonksiyonuna aktararak endpoint router'ını oluşturur ve FastAPI application'a bağlar. Bu yaklaşım endpoint dependency'sini global state yerine açık dependency injection ile sağlar.

Akış:

```text
main.py
   │
   ▼
FastAPI
   │
   ▼
api.endpoints
   │
   ▼
POST /ask
```

Endpoint içerisinde business logic bulunmaz.

---

# 15. Main'in Public API'si

`main.py` içerisinde framework için özel bir business method tanımlanmayacaktır.

Public application entry point:

```python
app: FastAPI
```

olacaktır.

Uygulama runtime tarafından bu FastAPI instance üzerinden başlatılır.

---

# 16. Hata Yönetimi

`main.py` doğrudan Tool operasyon hatalarını yönetmez.

Tool sonuçları `ToolResult` üzerinden ilgili katmanlara aktarılır.

Framework exception'ları ilgili bileşenler tarafından fırlatılır.

Global exception handling ihtiyacı oluşursa API katmanında veya FastAPI exception handler mekanizması üzerinden ele alınabilir.

İlk sürümde `main.py` içerisinde karmaşık global error handling bulunmayacaktır.

---

# 17. Startup ve Shutdown

İlk sürümde temel instance oluşturma işlemi uygulama başlangıcında gerçekleştirilecektir.

İleride ihtiyaç oluşursa;

- Startup validation
- Resource initialization
- Resource cleanup
- Database connection
- External service health checks

gibi işlemler FastAPI lifecycle mekanizmaları üzerinden eklenebilir.

İlk sürümde özel startup/shutdown logic minimum seviyede tutulacaktır.

---

# 18. Sorumlulukları

`main.py`;

- Settings oluşturmak.
- Service instance'larını oluşturmak.
- Tool instance'larını oluşturmak.
- Registry oluşturmak.
- Tool'ları Registry'ye kaydetmek.
- Brain oluşturmak.
- Orchestrator oluşturmak.
- FastAPI application oluşturmak.
- API router'ını application'a bağlamak.
- Dependency graph'ı merkezi olarak kurmak.

---

# 19. Sorumlu Olmadığı İşler

`main.py`;

- Tool çalıştırmaz.
- Tool seçmez.
- Brain kararlarını yönetmez.
- Prompt oluşturmaz.
- PDF okumaz.
- Chunking yapmaz.
- Embedding üretmez.
- VectorStore işlemi yapmaz.
- HTTP request işleme mantığını uygulamaz.
- Business logic içermez.
- Request Context oluşturmaz.
- ToolResult işlemez.

Request işleme mantığı `api/endpoints.py` içerisinde, sistem iş akışı ise `Orchestrator` içerisinde gerçekleştirilir.

---

# 20. Bağımlılıklar

`main.py` aşağıdaki bileşenleri import ederek birbirine bağlar:

```text
config.settings
services.llm
services.embedding
services.pdf_loader

tools.pdf_qa
tools.document_analysis

agent.registry
agent.brain
agent.orchestrator

api.endpoints
```

`main.py` bu bileşenlerin birbirleriyle nasıl bağlandığını bilir.

Diğer bileşenler `main.py`'yi bilmez.

---

# 21. Tasarım Kararları

- `main.py` composition root olarak kullanılacaktır.
- Tüm uzun ömürlü dependency'ler application başlangıcında oluşturulacaktır.
- Settings tek instance olarak oluşturulacaktır.
- Service instance'ları application boyunca yeniden kullanılacaktır.
- Tool instance'ları application başlangıcında oluşturulacaktır.
- Registry application boyunca tek instance olarak kullanılacaktır.
- Brain application boyunca tek instance olarak kullanılacaktır.
- Orchestrator application boyunca tek instance olarak kullanılacaktır.
- Tool'lar Registry'ye yalnızca application başlangıcında kaydedilecektir.
- API router `main.py` tarafından FastAPI application'a bağlanacaktır.
- Dependency injection merkezi olarak `main.py` üzerinden yapılacaktır.
- `main.py` business logic içermeyecektir.

---

# 22. Alternatif Tasarımlar

## Her bileşenin kendi dependency'sini oluşturması

**Reddedildi.**

Sebep;

Dependency graph'ın dağılmasına ve aynı Service'ten birden fazla instance oluşturulmasına neden olabilir.

Composition root üzerinden merkezi dependency injection daha kontrollüdür.

---

## Request başına Brain oluşturulması

**Reddedildi.**

Sebep;

Brain stateless ve uygulama yaşam süresi boyunca kullanılabilen bir bileşendir.

Request başına yeni instance oluşturmak gereksizdir.

---

## Request başına Tool oluşturulması

**Reddedildi.**

Sebep;

Tool'lar Registry tarafından uygulama boyunca saklanmaktadır.

Request başına tekrar oluşturulmaları gereksiz instance üretimine neden olur.

---

## Tool'ların main.py içerisinde çalıştırılması

**Reddedildi.**

Sebep;

`main.py` yalnızca dependency wiring yapmalıdır.

Tool çalışma akışı Orchestrator tarafından yönetilir.

---

## API endpoint'lerinin main.py içerisinde tanımlanması

**Reddedildi.**

Sebep;

HTTP katmanı `api/endpoints.py` içerisinde tutulmalıdır.

`main.py` yalnızca router'ı application'a bağlamalıdır.

---

# 23. Gelecekte Genişletme Noktaları

İlerleyen sürümlerde:

- Application lifecycle management
- Dependency providers
- Health checks
- Database initialization
- Persistent storage
- Background workers
- Graceful shutdown
- Environment-specific application configuration

gibi özellikler eklenebilir.

Bu özellikler mevcut composition root yaklaşımı korunarak eklenebilir.

---

# 24. Implementasyon Notları

- `main.py` içerisinde önce `Settings` oluşturulacaktır.
- Settings gerekli Service'lere aktarılacaktır.
- `LLMService`, `EmbeddingService` ve `PDFLoader` application seviyesinde oluşturulacaktır.
- `VectorStore`, PDFQATool tarafından request işleme sırasında oluşturulacaktır.
- `PDFQATool` ve `DocumentAnalysisTool` gerekli Service dependency'leri ile oluşturulacaktır.
- Registry oluşturulacak ve Tool'lar Registry'ye kaydedilecektir.
- Brain, gerekli Registry ve LLMService dependency'leri ile oluşturulacaktır.
- Orchestrator, Brain ve Registry dependency'leri ile oluşturulacaktır.
- FastAPI application instance'ı oluşturulacaktır.
- `api.endpoints` router'ı FastAPI application'a bağlanacaktır.
- Uygulama runtime tarafından `app` instance'ı üzerinden başlatılacaktır.
- `main.py` içerisinde request başına çalışan business logic bulunmayacaktır.

---

# 31. V2 AGENT RUNTIME: NATIVE FUNCTION CALLING

## Amaç

V2, LLM'den tool adı içeren serbest JSON istemek yerine sağlayıcının native
function-calling mekanizmasını kullanacaktır. Model yalnızca yapılandırılmış
bir `ToolCall` üretir; Tool'un çalıştırılması her zaman Orchestrator tarafından
yapılır.

## Yeni Veri Kontratları

- `ToolDefinition`: Tool adı, açıklaması ve JSON Schema parametre sözleşmesi.
- `ToolCall`: modelin ürettiği `call_id`, tool adı ve argümanları.
- Tool'a özel Pydantic argüman modelleri: örneğin `PdfQAArguments`.
- `LLMResponse`: sağlayıcıdan gelen metin veya native tool call listesinin
  framework-bağımsız temsili.

## Sorumluluk Dağılımı

- `BaseTool`, kendi argüman şemasını `ToolDefinition`a dönüştürür; Gemini SDK
  türlerini bilmez.
- `LLMService`, framework tanımlarını Gemini `FunctionDeclaration`larına
  dönüştürür ve otomatik tool çalıştırmayı kapatır.
- `Brain`, metin yanıtı ile native tool çağrısı arasında karar modeli üretir.
- `Orchestrator`, Registry üzerinden Tool'u alır, argümanları Pydantic ile
  doğrular ve Tool'u çalıştırır.

## İlk Sürüm Sınırı

Native function-calling v2.1'de her model turunda en fazla bir tool call
işlenir. Multi-step Agent Loop ve AgentRunState sonraki sürümde eklenecektir.

---

# 32. V2.2 AGENT STATE CONTRACT

## State Türleri

- `AgentRunState`: Yalnızca tek bir HTTP request boyunca yaşayan çalışma
  durumudur. `session_id`, adım sayısı, tool execution kayıtları ve run
  durumunu taşır.
- `ConversationState`: Aynı `session_id` için birden fazla request boyunca
  yaşayacak konuşma geçmişidir.

## Veri Modelleri

- `ToolExecution`, bir `ToolCall` ile buna ait `ToolResult`ı birlikte saklar.
- `RunStatus`, yalnızca `RUNNING`, `COMPLETED`, `MAX_STEPS_REACHED` veya
  `FAILED` değerlerini kabul eder.
- `ConversationMessage`, yalnızca `user` veya `assistant` rolü ve boş olmayan
  metin içerebilir.

## Sınırlar

State; PDF dosya yolunu, PDF metnini, FAISS index'ini, embedding vektörlerini,
service veya tool instance'larını saklamaz. `AgentRunState` kalıcı storage'a
yazılmaz; yalnızca `ConversationState` sonraki MemoryManager aşamasında
session bazlı storage'a kaydedilecektir.

---

# 33. V2.3 CONTROLLED AGENT LOOP

## Akış

`Orchestrator`, bir `AgentRunState` oluşturarak Brain'i tekrar eden turlarda
çağırır. Brain metin döndürürse run `COMPLETED` olur ve biter. Brain native
`ToolCall` döndürürse Orchestrator Tool'u Registry'den alır, argümanlarını
doğrular, Tool'u çalıştırır ve oluşan `ToolExecution`ı RunState'e ekler.

## Gemini Function Response

Her yeni Brain turunda `LLMService`, önceki `ToolExecution` kayıtlarını Gemini
`function_call` ve buna karşılık gelen `function_response` mesajları olarak
gönderir. Başarılı Tool sonucu `output`, başarısız Tool sonucu `error` alanı
ile iletilir.

## Güvenlik Sınırı

`Settings.max_agent_steps` varsayılan olarak 4, minimum 1 ve maksimum 8'dir.
Limit yalnız yeni bir Tool çalıştırılmadan önce kontrol edilir. Böylece son
izinli Tool sonucundan sonra modelin nihai metin üretmesine izin verilir. Limit
aşıldığında `AgentLoopLimitError` fırlatılır ve run durumu
`MAX_STEPS_REACHED` olur.

---

# 34. V2.4 CONVERSATION MEMORY

## Storage Katmanı

`ConversationStore`, `load(session_id)` ve `save(state)` kontratını tanımlar.
İlk implementasyon `InMemoryConversationStore`dur; state uygulama çalışırken
bir sözlükte tutulur ve uygulama kapandığında silinir. Store, hem yüklemede hem
kaydetmede deep copy kullanır; çağıran katman storage içindeki nesneyi dolaylı
olarak değiştiremez.

## MemoryManager

`MemoryManager`, Orchestrator'ın hafızaya erişebileceği tek bileşendir.
Orchestrator request başında state'i yükler, nihai yanıt oluştuğunda user ve
assistant mesajlarını ekleyip state'i kaydeder. Tool instance'ları, PDF yolu,
PDF metni ve `AgentRunState` kalıcı konuşma hafızasına yazılmaz.

## Session ve History Window

Frontend bir `crypto.randomUUID()` üretip `localStorage`da saklar ve her
`/ask` isteğinde `session_id` olarak gönderir. API aynı ID'yi response içinde
geri döndürür. `Settings.max_conversation_messages` varsayılan 10, minimum 2,
maksimum 50'dir; MemoryManager yalnız son mesajları saklar.

---

# 35. V3 PERSISTENCE FOUNDATION

## Amaç

V3'ün ilk adımı, anonim ve yalnızca RAM'de yaşayan konuşma state'inin yerine
kullanıcıya ait kalıcı konuşmalar için ilişkisel veri temelini kurmaktır.
İlk geliştirme veritabanı SQLite'tır; model ve erişim katmanı ileride
PostgreSQL'e geçirilebilecek şekilde SQLAlchemy 2.0 ORM üzerinde kurulacaktır.

## Veri Modeli

- `User`: benzersiz e-posta, yalnızca parola hash'i ve oluşturulma zamanı.
- `Conversation`: bir `User`a ait başlık ve oluşturulma/güncellenme zamanları.
- `Message`: bir `Conversation`a ait `user` veya `assistant` rolü, içerik ve
  oluşturulma zamanı.

İlişkiler `User 1—N Conversation 1—N Message` şeklindedir. `Conversation`
kaydı sahipsiz, `Message` kaydı ise konuşmasız olamaz. Kullanıcı silinirse
konuşmaları; konuşma silinirse mesajları ilişki üzerinden silinecek biçimde
tasarlanır.

## Sınırlar

- `password_hash` dışında hiçbir zaman düz metin parola saklanmaz.
- Yerel `agenith.db` dosyası `.gitignore` içindedir ve Git'e eklenmez.
- Bu aşama yalnız tablo şeması ve bağlantı yardımcılarını kurar; auth endpoint'i,
  kalıcı `ConversationStore` ve UI entegrasyonu sonraki aşamalardadır.
- `create_all_tables()` yalnız yerel ilk kurulum yardımcısıdır. Canlı ortamda
  şema değişiklikleri ileride migration aracılığıyla yönetilecektir.

---

# 36. V3 REPOSITORY LAYER

## Sorumluluklar

- `UserRepository`, kullanıcıyı ID veya e-posta ile bulur ve yeni kullanıcı
  kaydını oluşturur.
- `ConversationRepository`, konuşma oluşturur, yalnız sahibi olan kullanıcı
  için konuşma getirir, kullanıcının konuşmalarını en güncelten eskiye listeler
  ve konuşmaya mesaj ekler.
- Repository'ler `Session` alır; `commit()` veya HTTP hata yönetimi yapmaz.
  Transaction'ın tamamlanması veya geri alınması bir sonraki service katmanının
  sorumluluğudur.

## Sahiplik Sınırı

Bir konuşma yalnız `conversation_id` ile yüklenmez. Her erişim sorgusu
`conversation_id` ile birlikte giriş yapmış kullanıcının `user_id` değerini
kontrol eder. Böylece başka bir kullanıcının tahmin edilen konuşma ID'siyle
okunması veya değiştirilmesi engellenir.

## Mesaj Zamanı

Yeni mesaj eklendiğinde repository ilgili `Conversation.updated_at` alanını
UTC zamanı ile günceller. Sohbet listesi bu alana göre azalan sıralanır.

---

# 37. V3 AUTHENTICATION CORE

## Katmanlar

- `RegisterRequest` ve `LoginRequest`, HTTP'den bağımsız Pydantic giriş
  sözleşmeleridir. E-posta normalize edilir, kayıt parolası 12–128 karakter
  aralığında olmalıdır.
- `PasswordService`, `pwdlib`in önerilen Argon2 ayarını kullanarak parola hash'i
  üretir ve doğrular. Düz parola kalıcı storage'a yazılmaz.
- `AuthService`, yinelenen e-posta kontrolünü, parola hash'ini, kullanıcı
  oluşturmayı ve transaction commit/rollback davranışını yönetir.
- `TokenService`, kısa ömürlü HS256 imzalı JWT üretir ve doğrular. Token'ın
  `sub` alanında yalnız kullanıcı ID'si, `exp` alanında son geçerlilik zamanı
  bulunur.

## Güvenlik Sınırları

- Girişte kullanıcı bulunamaması ile yanlış parola aynı
  `InvalidCredentialsError` sonucunu üretir. Kullanıcı bulunamadığında da
  benzer hash maliyeti çalıştırılır; e-posta varlığını zaman farkından çıkarma
  olasılığı azaltılır.
- JWT imzalıdır fakat şifreli kabul edilmez; token içine parola, parola hash'i,
  API anahtarı veya hassas bilgi yazılmaz.
- HS256 anahtarı UTF-8 olarak en az 32 bayt olmalıdır.
- Bu aşama auth iş mantığını test eder; JWT secret ayarı, HttpOnly cookie,
  FastAPI endpoint'leri ve `current_user` dependency'si sonraki aşamadadır.

---

# 38. V3 AUTHENTICATED PERSISTENT MEMORY

## HTTP Kimlik Akışı

- `/auth/register` kullanıcıyı oluşturur ve kısa ömürlü JWT'yi HttpOnly
  cookie olarak yazar.
- `/auth/login` kullanıcı bilgilerini doğrular ve aynı cookie'yi yeniler.
- `/auth/logout` cookie'yi tarayıcıdan siler.
- `/auth/me` ve `/ask`, `get_current_user` dependency'si üzerinden geçerli
  kullanıcı gerektirir.
- `/ask`, doğrulanan kullanıcının ID'sini `Context.user_id` alanına aktarır.

## Kalıcı Konuşma Store'u

`SQLAlchemyConversationStore`, `MemoryManager` ile ilişkisel veritabanı
arasındaki adaptördür. Her konuşma `(user_id, session_id)` ikilisiyle bulunur;
aynı session ID farklı kullanıcıların mesajlarını birbirine açmaz.

Store bütün mesajları veritabanında tutar ve yeni mesajları sona ekler.
`MemoryManager` yalnız Brain'e gönderilen görünümü
`max_conversation_messages` ile sınırlar. Böylece eski mesajlar kalıcı
geçmişten silinmeden LLM context'i ve token kullanımı kontrol altında tutulur.

## Sonraki Sınır

Kalıcı kayıt altyapısı hazırdır. Konuşmaları listeleme, tek konuşmayı getirme
ve silme HTTP endpoint'leri ile bunların web arayüzü sonraki aşamadadır.

---

# 39. V3 CONVERSATION MANAGEMENT API

## HTTP Sözleşmesi

- `GET /conversations`, giriş yapmış kullanıcının konuşmalarını
  `updated_at` alanına göre en yeniden eskiye listeler. Liste yanıtı mesajları
  içermez; böylece büyüyen geçmiş gereksiz yere taşınmaz.
- `GET /conversations/{session_id}`, yalnız giriş yapmış kullanıcıya ait olan
  konuşmayı ve zaman sırasındaki mesajlarını döndürür.
- `DELETE /conversations/{session_id}`, yalnız giriş yapmış kullanıcıya ait
  konuşmayı siler. ORM ilişkisi nedeniyle konuşmanın mesajları da birlikte
  silinir.

## Katmanlar ve Güvenlik

`ConversationRepository` SQLAlchemy sorgularını ve silme işlemini kapsüller.
`ConversationService` sahiplik kontrolünü, bulunamadı davranışını ve silme
transaction'ını yönetir. FastAPI router'ı ise service sonucunu HTTP yanıtına
çevirir.

Detay ve silme sorguları yalnız `session_id` kullanmaz; her zaman doğrulanmış
`current_user.id` değeriyle birlikte çalışır. Var olmayan konuşma ile başka
kullanıcıya ait konuşma aynı `404` yanıtını üretir. Böylece API, bir konuşmanın
başka bir kullanıcıda var olup olmadığını da açığa çıkarmaz.

## Sonraki Sınır

Konuşma yönetimi API'si hazırdır. Sıradaki adım bu endpoint'leri web
arayüzündeki konuşma geçmişi paneline bağlamaktır.

---

# 40. V1.0 DOKÜMAN KÜTÜPHANESİ, HİBRİT RAG VE ŞEFFAF AGENT

API sözleşmesinin tamamı `docs/V1_PLAN.md` içindedir; bu bölüm mimariyi özetler.

## Kalıcı Doküman Kütüphanesi

- `Document` (id, user_id, filename, stored_path, page_count, chunk_count,
  size_bytes, created_at) ve `DocumentChunk` (document_id, chunk_index,
  page_number, text, embedding) tabloları eklendi. Embedding'ler float32 byte
  dizisi olarak saklanır (JSON listesine göre yaklaşık 4 kat küçük).
- `DocumentService.ingest` akışı: içerik tipi + `%PDF` imzası + boyut kontrolü
  (`MAX_UPLOAD_MB`, aşımda 413) → `PDFLoader.load_pages` ile sayfa bazlı metin →
  `TextChunker` (karakter tabanlı, `CHUNK_SIZE`/`CHUNK_OVERLAP`, chunk'lar sayfa
  sınırını asla geçmez) → 100'lük gruplar halinde embedding
  (`asyncio.to_thread` ile event loop bloklanmaz) → dosya
  `UPLOAD_DIR/<user_id>/<uuid>.pdf` altına yazılır → satırlar kaydedilir.
  Metin çıkarılamayan PDF 400 ile reddedilir. Veritabanı yazımı başarısız olursa
  dosya geri silinir.
- `DocumentRepository` her sorguyu `user_id` ile filtreler; başka kullanıcının
  dokümanı "yok" (404) gibi davranır.
- Eski SQLite veritabanları için `apply_lightweight_migrations`, `messages`
  tablosuna eksikse `meta` kolonunu idempotent biçimde ekler.

## Hibrit Retrieval Pipeline'ı

`HybridRetriever.retrieve(user_id, question, document_ids)`:

1. Kapsamdaki chunk'lar yüklenir. BM25 ve FAISS indeksleri
   `(user_id, doküman id'leri, en büyük chunk id, chunk sayısı)` anahtarıyla
   küçük bir LRU cache'te tutulur; yeni yükleme/silme anahtarı değiştirir.
2. Lexical: `services/bm25.py` içindeki Okapi BM25 (k1=1.5, b=0.75). Tokenizer
   Türkçe I/İ/ı harflerini ve aksanları normalize eder ("ozet" ≈ "özet").
3. Dense: `VectorStore` normalize edilmiş vektörlerle `IndexFlatIP` kullanır,
   yani skor cosine benzerliğidir. Query embedding alınamazsa yalnız BM25 ile
   devam edilir.
4. Reciprocal Rank Fusion (k=60) iki sıralamayı birleştirir.
5. İlk `RERANK_CANDIDATES` aday `LLMReranker` ile 0-10 arası puanlanır
   (JSON çıktı toleranslı ayrıştırılır). LLM hatası veya bozuk çıktıda fused
   sıra korunur. `ENABLE_LLM_RERANK=false` bu adımı kapatır.
6. İlk `TOP_K` pasaj `RetrievedChunk` olarak döner.

## Tool'lar

- `search_documents(question, document_ids?)`: hibrit retrieval + numaralı
  pasajlarla cevap prompt'u; çıktı `{"answer", "sources"}`. Kullanıcının
  seçtiği kapsam kesin sınırdır; LLM'in istediği id'ler bu kapsamla kesiştirilir.
- `document_analysis(instruction, document_id?)`: kütüphanedeki chunk'lar
  üzerinde map-reduce. Chunk'lar en fazla `ANALYSIS_MAX_GROUPS` gruba
  birleştirilir; LLM çağrı sayısı sınırlıdır.
- `list_documents()`: kullanıcının kütüphanesi.
- Eski `pdf_qa` tool'u (her istekte yeniden embedding üretiyordu) kaldırıldı.
  `Context.pdf_path` yerine `Context.document_ids` (istek kapsamı) kullanılır.
- Brain prompt'u kütüphane listesini, istek kapsamını, tool seçim kurallarını,
  kullanıcının dilinde cevap verme ve `[n]` atıflarını koruma kuralını içerir.

## Şeffaflık Sözleşmesi

- `Orchestrator` her tool çağrısını `AgentStep(tool, arguments, success,
  summary)` olarak kaydeder. Bilinmeyen tool, geçersiz argüman veya tool
  içinde fırlayan exception isteği düşürmez; başarısız adım olarak kaydedilir
  ve hata LLM'e geri beslenir.
- `SourceCollector` atıf numaralarını tek bir çalıştırma boyunca tekil tutar:
  ilk arama kendi numaralarını korur, sonraki aramaların kaynakları ve cevap
  metnindeki `[n]` işaretleri LLM'e gösterilmeden önce yeniden numaralanır.
  Böylece final cevaptaki atıflar `sources` listesiyle eşleşir.
- `AgentResponse` = `response` + `sources` + `steps`. Asistan mesajları
  `Message.meta` içinde `{"sources": [...], "steps": [...]}` olarak saklanır ve
  `GET /conversations/{session_id}` her mesajda bu alanları döndürür.
- Konuşma başlığı ilk kullanıcı mesajının en fazla 60 karakteridir.
- `GET /health` → `{"status": "ok", "version": "1.0.0"}`; sürüm yalnız
  `config/version.py` içinde tanımlıdır.
