# ServiceApp API Reference

Generated automatically from backend C# source. Static analysis only; validate routes and behavior against the running service.

**Actions discovered:** 140

## AccountController · AddUserToStripe

**HTTP:** POST  
**Route:** api/Account/add  
**Source:** AccountController.cs

No XML summary found.

### Signature

public IHttpActionResult AddUserToStripe()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · AppleLogin

**HTTP:** POST  
**Route:** api/Account  
**Source:** AccountController.cs

/// Get Auth Token for Apple authentication ///

### Signature

public async Task<IHttpActionResult> AppleLogin([FromBody] string userToken)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| userToken | [FromBody] string userToken | Description not present in XML comments. |

---

## AccountController · ChangePassword

**HTTP:** PUT  
**Route:** api/Account  
**Source:** AccountController.cs

/// Change password ///

### Signature

public async Task<IHttpActionResult> ChangePassword(ChangePasswordRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | ChangePasswordRequest request |  |

---

## AccountController · CreditCard

**HTTP:** POST  
**Route:** api/Account  
**Source:** AccountController.cs

/// Register credit card ///

### Signature

public IHttpActionResult CreditCard(CreditCardModel.CreditCard request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | CreditCardModel.CreditCard request |  |

---

## AccountController · CreditCard

**HTTP:** DELETE  
**Route:** api/Account  
**Source:** AccountController.cs

/// Delete registered credit card ///

### Signature

public IHttpActionResult CreditCard()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · DeleteContact

**HTTP:** DELETE  
**Route:** api/Account/deleteContact  
**Source:** AccountController.cs

No XML summary found.

### Signature

public IHttpActionResult DeleteContact()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · DeleteUserPhoto

**HTTP:** DELETE  
**Route:** api/Account/contacts/image/delete  
**Source:** AccountController.cs

/// Delete user photo ///

### Signature

public IHttpActionResult DeleteUserPhoto()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · Disassociate

**HTTP:** POST  
**Route:** api/{controller}/Disassociate/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public async Task<ActionResult> Disassociate(string loginProvider, string providerKey)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| loginProvider | string loginProvider | Description not present in XML comments. |
| providerKey | string providerKey | Description not present in XML comments. |

---

## AccountController · ExternalLogin

**HTTP:** POST  
**Route:** api/{controller}/ExternalLogin/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public ActionResult ExternalLogin(string provider, string returnUrl)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| provider | string provider | Description not present in XML comments. |
| returnUrl | string returnUrl | Description not present in XML comments. |

---

## AccountController · ExternalLoginConfirmation

**HTTP:** POST  
**Route:** api/{controller}/ExternalLoginConfirmation/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public async Task<ActionResult> ExternalLoginConfirmation(ExternalLoginConfirmationViewModel model, string returnUrl)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | ExternalLoginConfirmationViewModel model | Description not present in XML comments. |
| returnUrl | string returnUrl | Description not present in XML comments. |

---

## AccountController · FacebookLogin

**HTTP:** POST  
**Route:** api/Account  
**Source:** AccountController.cs

/// Get Auth Token for Facebook authentication ///

### Signature

public async Task<IHttpActionResult> FacebookLogin([FromBody] string userToken)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| userToken | [FromBody] string userToken | Description not present in XML comments. |

---

## AccountController · GetServiceEnabled

**HTTP:** GET  
**Route:** api/Account/contact/serviceEnabled  
**Source:** AccountController.cs

/// Get value from the field Service Enabled ///

### Signature

public IHttpActionResult GetServiceEnabled()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · GetUserData

**HTTP:** GET  
**Route:** api/Account  
**Source:** AccountController.cs

/// Get user profile ///

### Signature

public IHttpActionResult GetUserData()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · GetUserDataByPhone

**HTTP:** GET  
**Route:** api/Account  
**Source:** AccountController.cs

/// Get user profile by phone ///

### Signature

public async Task<IHttpActionResult> GetUserDataByPhone(string phoneNumber, string smsCode)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| phoneNumber | string phoneNumber | Description not present in XML comments. |
| smsCode | string smsCode | Description not present in XML comments. |

---

## AccountController · GoogleLogin

**HTTP:** POST  
**Route:** api/Account  
**Source:** AccountController.cs

/// Get Auth Token for Google authentication ///

### Signature

public async Task<IHttpActionResult> GoogleLogin([FromBody]string userToken)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| userToken | [FromBody]string userToken | Description not present in XML comments. |

---

## AccountController · HealthCheck

**HTTP:** GET  
**Route:** api/Account/healthCheck  
**Source:** AccountController.cs

No XML summary found.

### Signature

public IHttpActionResult HealthCheck()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · Language

**HTTP:** GET  
**Route:** api/{controller}/Language/{id}  
**Source:** AccountController.cs

/// Ustawienie domyślnego języka na pdostawie wartości z MD ///

### Signature

public ActionResult Language()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · Language

**HTTP:** POST  
**Route:** api/{controller}/Language/{id}  
**Source:** AccountController.cs

/// Ustawienie domyślnego języka na podstawie wartości z MD ///

### Signature

public ActionResult Language(string languageCode)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| languageCode | string languageCode | Description not present in XML comments. |

---

## AccountController · LinkLogin

**HTTP:** POST  
**Route:** api/{controller}/LinkLogin/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public ActionResult LinkLogin(string provider)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| provider | string provider | Description not present in XML comments. |

---

## AccountController · Login

**HTTP:** POST  
**Route:** api/{controller}/Login/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public async Task<ActionResult> Login(LoginViewModel model, string returnUrl)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | LoginViewModel model | Description not present in XML comments. |
| returnUrl | string returnUrl | Description not present in XML comments. |

---

## AccountController · Manage

**HTTP:** POST  
**Route:** api/{controller}/Manage/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public async Task<ActionResult> Manage(ManageUserViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | ManageUserViewModel model | Description not present in XML comments. |

---

## AccountController · PasswordReminder

**HTTP:** POST  
**Route:** api/{controller}/PasswordReminder/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public async Task<ActionResult> PasswordReminder(PasswordReminderViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | PasswordReminderViewModel model | Description not present in XML comments. |

---

## AccountController · Register

**HTTP:** POST  
**Route:** api/{controller}/Register/{id}  
**Source:** AccountController.cs

No XML summary found.

### Signature

public async Task<ActionResult> Register(RegisterViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | RegisterViewModel model | Description not present in XML comments. |

---

## AccountController · Token

**HTTP:** POST  
**Route:** api/Account  
**Source:** AccountController.cs

/// Get Auth Token ///

### Signature

public async Task<IHttpActionResult> Token(TokenRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | TokenRequest request | Description not present in XML comments. |

---

## AccountController · TokenTest

**HTTP:** GET  
**Route:** api/Account  
**Source:** AccountController.cs

No XML summary found.

### Signature

public IHttpActionResult TokenTest()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## AccountController · UploadUserPhoto

**HTTP:** POST  
**Route:** api/Account/contacts/image/upload  
**Source:** AccountController.cs

/// Upload user photo ///

### Signature

public IHttpActionResult UploadUserPhoto([FromBody] UploadUserPhoto request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | [FromBody] UploadUserPhoto request |  |

---

## BillsController · PaymentError

**HTTP:** POST  
**Route:** api/{controller}/PaymentError/{id}  
**Source:** BillsController.cs

/// Błędna obsługa płatności Przelewy24 ///

### Signature

public ActionResult PaymentError(string p24_session_id, string p24_order_id, string p24_kwota, string p24_error_code, string p24_order_id_full, string p24_crc)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| p24_session_id | string p24_session_id | id sesji |
| p24_order_id | string p24_order_id | id zamówienia |
| p24_kwota | string p24_kwota | kwota |
| p24_error_code | string p24_error_code | Description not present in XML comments. |
| p24_order_id_full | string p24_order_id_full |  |
| p24_crc | string p24_crc | klucz |

---

## BillsController · PaymentOk

**HTTP:** POST  
**Route:** api/{controller}/PaymentOk/{id}  
**Source:** BillsController.cs

/// Pozytywna obsługa płatności Przelewy24 ///

### Signature

public ActionResult PaymentOk(string p24_session_id, string p24_order_id, string p24_kwota, string p24_karta, string p24_order_id_full, string p24_crc)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| p24_session_id | string p24_session_id | id sesji |
| p24_order_id | string p24_order_id | id zamówienia |
| p24_kwota | string p24_kwota | kwota |
| p24_karta | string p24_karta | karta |
| p24_order_id_full | string p24_order_id_full |  |
| p24_crc | string p24_crc | klucz |

---

## CheckoutController · Checkout

**HTTP:** POST  
**Route:** api/{controller}/Checkout/{id}  
**Source:** CheckoutController.cs

/// CreatePayment for braintree payment ///

### Signature

public async Task<IHttpActionResult> Checkout(BraintreePaymentRequest payment)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| payment | BraintreePaymentRequest payment | Description not present in XML comments. |

---

## CheckoutController · GetBraintreeTransactionHistory

**HTTP:** GET  
**Route:** api/{controller}/GetBraintreeTransactionHistory/{id}  
**Source:** CheckoutController.cs

/// Get Braintree Transaction History for braintree payment ///

### Signature

public IHttpActionResult GetBraintreeTransactionHistory(string customerId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| customerId | string customerId | Description not present in XML comments. |

---

## CheckoutController · GetClientToken

**HTTP:** GET  
**Route:** api/{controller}/GetClientToken/{id}  
**Source:** CheckoutController.cs

/// GetClientToken for braintree payment ///

### Signature

public IHttpActionResult GetClientToken(string customerId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| customerId | string customerId | Description not present in XML comments. |

---

## ClientController · DeletePendingOrder

**HTTP:** POST  
**Route:** api/{controller}/DeletePendingOrder/{id}  
**Source:** ClientController.cs

/// Delete pending order ///

### Signature

public IHttpActionResult DeletePendingOrder(DeleteOrderRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | DeleteOrderRequest request |  |

---

## CommunityController · AddAdvance

**HTTP:** POST  
**Route:** api/Community/advances/add  
**Source:** CommunityController.cs

No XML summary found.

### Signature

public IHttpActionResult AddAdvance(AddAdvanceRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | AddAdvanceRequest request | Description not present in XML comments. |

---

## CommunityController · CheckIfCommunityMember

**HTTP:** GET  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Check if user is community member ///

### Signature

public IHttpActionResult CheckIfCommunityMember()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## CommunityController · GetCommunity

**HTTP:** POST  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Lista wspólnot mieszkaniowych ///

### Signature

public HttpResponseMessage GetCommunity(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## CommunityController · GetCommunityFinanceInfo

**HTTP:** POST  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Informacje finansowe ///

### Signature

public HttpResponseMessage GetCommunityFinanceInfo(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## CommunityController · GetCommunityInfo

**HTTP:** POST  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Szczegółowa informacja o wspólnocie ///

### Signature

public HttpResponseMessage GetCommunityInfo(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## CommunityController · GetCommunityManagement

**HTTP:** POST  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Zarząd ///

### Signature

public HttpResponseMessage GetCommunityManagement(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req |  |

---

## CommunityController · GetCommunityMembers

**HTTP:** POST  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Członkowie wspólnoty ///

### Signature

public HttpResponseMessage GetCommunityMembers(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## CommunityController · GetContactDetails

**HTTP:** GET  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Get community data ///

### Signature

public IHttpActionResult GetContactDetails()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## CommunityController · Management

**HTTP:** GET  
**Route:** api/{controller}/Management/{id}  
**Source:** CommunityController.cs

/// Zarząd ///

### Signature

public ActionResult Management()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## CommunityController · Management

**HTTP:** POST  
**Route:** api/{controller}/Management/{id}  
**Source:** CommunityController.cs

/// Zarząd ///

### Signature

public ActionResult Management(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## CommunityController · RegisterFailureReport

**HTTP:** POST  
**Route:** api/Community  
**Source:** CommunityController.cs

/// Register failure report ///

### Signature

public IHttpActionResult RegisterFailureReport(RegisterReport request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RegisterReport request | Description not present in XML comments. |

---

## CorrespondenceController · EmailSend

**HTTP:** GET  
**Route:** api/{controller}/EmailSend/{id}  
**Source:** CorrespondenceController.cs

/// Wysyłanie maila z poziomu administratora ///

### Signature

public ActionResult EmailSend()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## CorrespondenceController · EmailSend

**HTTP:** POST  
**Route:** api/{controller}/EmailSend/{id}  
**Source:** CorrespondenceController.cs

/// Wysłanie/zapisanie emaila ///

### Signature

public ActionResult EmailSend(EmailViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | EmailViewModel model | obiekt email |

---

## DictionariesController · CreditCardType

**HTTP:** GET  
**Route:** api/{controller}/CreditCardType/{id}  
**Source:** DictionariesController.cs

/// Get credit cards types ///

### Signature

public IHttpActionResult CreditCardType()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DictionariesController · GetAccountType

**HTTP:** GET  
**Route:** api/{controller}/GetAccountType/{id}  
**Source:** DictionariesController.cs

/// Pobranie typu konta ///

### Signature

public IHttpActionResult GetAccountType()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DictionariesController · GetAllTypesServices

**HTTP:** GET  
**Route:** api/{controller}/GetAllTypesServices/{id}  
**Source:** DictionariesController.cs

/// Pobranie całej listy typu świadczonych usług ///

### Signature

public IHttpActionResult GetAllTypesServices()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DictionariesController · GetCountries

**HTTP:** GET  
**Route:** api/{controller}/GetCountries/{id}  
**Source:** DictionariesController.cs

/// Pobierz listę Państw wraz kodem kierunkowym ///

### Signature

public IHttpActionResult GetCountries()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DictionariesController · GetDistanceArea

**HTTP:** GET  
**Route:** api/{controller}/GetDistanceArea/{id}  
**Source:** DictionariesController.cs

/// Pobranie wartości odległości świadczonych usług ///

### Signature

public IHttpActionResult GetDistanceArea()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DictionariesController · GetFailureSubjects

**HTTP:** GET  
**Route:** api/{controller}/GetFailureSubjects/{id}  
**Source:** DictionariesController.cs

/// Get failure subjects ///

### Signature

public IHttpActionResult GetFailureSubjects()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DocumentsController · AdAdd

**HTTP:** GET  
**Route:** api/{controller}/AdAdd/{id}  
**Source:** DocumentsController.cs

/// Dodanie ogłoszenia - zaczytanie danych ///

### Signature

public ActionResult AdAdd()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## DocumentsController · AdAdd

**HTTP:** POST  
**Route:** api/{controller}/AdAdd/{id}  
**Source:** DocumentsController.cs

/// Dodanie ogłoszenia - zapisanie danych ///

### Signature

public ActionResult AdAdd(AddsViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | AddsViewModel model | Model ogłoszenie |

---

## DocumentsController · AdEdit

**HTTP:** GET  
**Route:** api/{controller}/AdEdit/{id}  
**Source:** DocumentsController.cs

/// Edycja ogłoszenia - zaczytanie wartości ///

### Signature

public ActionResult AdEdit(Guid id)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| id | Guid id | id edytowanego ogłoszenia |

---

## DocumentsController · AdEdit

**HTTP:** POST  
**Route:** api/{controller}/AdEdit/{id}  
**Source:** DocumentsController.cs

/// Edycja ogłoszenia - zapis wartości ///

### Signature

public ActionResult AdEdit(AddsViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | AddsViewModel model | model ogłoszenie |

---

## FinanceController · GetBills

**HTTP:** POST  
**Route:** api/{controller}/GetBills/{id}  
**Source:** FinanceController.cs

/// Rachunki ///

### Signature

public HttpResponseMessage GetBills(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## FinanceController · GetIncomes

**HTTP:** POST  
**Route:** api/{controller}/GetIncomes/{id}  
**Source:** FinanceController.cs

/// Wpłaty ///

### Signature

public HttpResponseMessage GetIncomes(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## FinanceController · GetInvoices

**HTTP:** POST  
**Route:** api/{controller}/GetInvoices/{id}  
**Source:** FinanceController.cs

/// Faktury IZarzadca ///

### Signature

public HttpResponseMessage GetInvoices(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## FinanceController · GetProfits

**HTTP:** POST  
**Route:** api/{controller}/GetProfits/{id}  
**Source:** FinanceController.cs

/// Przychód ///

### Signature

public HttpResponseMessage GetProfits(HttpRequestMessage req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | HttpRequestMessage req | request |

---

## FinancesController · AddBill

**HTTP:** GET  
**Route:** api/{controller}/AddBill/{id}  
**Source:** FinancesController.cs

/// Dodanie rachunku - zaczytanie danych ///

### Signature

public ViewResult AddBill()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## FinancesController · AddBill

**HTTP:** POST  
**Route:** api/{controller}/AddBill/{id}  
**Source:** FinancesController.cs

/// Dodanie rachunku - zapisanie danych ///

### Signature

public ViewResult AddBill(BillsViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | BillsViewModel model | model rachunku |

---

## FinancesController · ProfitAdd

**HTTP:** GET  
**Route:** api/{controller}/ProfitAdd/{id}  
**Source:** FinancesController.cs

/// Dodaj nowy dokument przchód - pobranie danych ///

### Signature

public ViewResult ProfitAdd()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## FinancesController · ProfitAdd

**HTTP:** POST  
**Route:** api/{controller}/ProfitAdd/{id}  
**Source:** FinancesController.cs

/// Dodaj nowy dokument przchód - zapisanie danych ///

### Signature

public ActionResult ProfitAdd(ProfitViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | ProfitViewModel model | Obiekt przychód |

---

## HomeController · CounterAdd

**HTTP:** GET  
**Route:** api/{controller}/CounterAdd/{id}  
**Source:** HomeController.cs

/// Dodaj odczyt licznika - pobranie danych ///

### Signature

public ActionResult CounterAdd(Guid id)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| id | Guid id | id licznika |

---

## HomeController · CounterAdd

**HTTP:** POST  
**Route:** api/{controller}/CounterAdd/{id}  
**Source:** HomeController.cs

/// Dodanie nowego odczyty licznika - zapis danych ///

### Signature

public ActionResult CounterAdd(CounterViewModel model, Guid id)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | CounterViewModel model | model licznika |
| id | Guid id | Description not present in XML comments. |

---

## HomeController · MyData

**HTTP:** POST  
**Route:** api/{controller}/MyData/{id}  
**Source:** HomeController.cs

/// Moje dane - zapisanie danych ///

### Signature

public ActionResult MyData(string email, string phone)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| email | string email | email |
| phone | string phone | telefon |

---

## NotificationsController · DeleteDevice

**HTTP:** POST  
**Route:** api/{controller}/DeleteDevice/{id}  
**Source:** NotificationsController.cs

/// Skasowanie urządzenie z systemu powiadomień Push ///

### Signature

public IHttpActionResult DeleteDevice(DeviceRegistrationBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | DeviceRegistrationBase request | Description not present in XML comments. |

---

## NotificationsController · RegisterOrUpdateDevice

**HTTP:** POST  
**Route:** api/{controller}/RegisterOrUpdateDevice/{id}  
**Source:** NotificationsController.cs

/// Rejestraja urządzenia do systemu powiadomień push ///

### Signature

public IHttpActionResult RegisterOrUpdateDevice(DeviceRegistration request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | DeviceRegistration request | Description not present in XML comments. |

---

## PaymentController · CreatePaymentIntent

**HTTP:** POST  
**Route:** api/Payment/create-payment-intent  
**Source:** PaymentController.cs

No XML summary found.

### Signature

public IHttpActionResult CreatePaymentIntent(BeginPaymentRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | BeginPaymentRequest request | Description not present in XML comments. |

---

## PaymentController · CreatePromotionPaymentIntent

**HTTP:** POST  
**Route:** api/Payment/create-promotion-payment-intent  
**Source:** PaymentController.cs

/// Begin a paid service promotion. Recipients (nearest potential clients) are notified via push /// only after Stripe confirms the payment through the endpoint. ///

### Signature

public IHttpActionResult CreatePromotionPaymentIntent(SendServicePromotionRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | SendServicePromotionRequest request |  |

---

## PaymentController · GetListPaymentMethods

**HTTP:** GET  
**Route:** api/Payment/list-payment-methods  
**Source:** PaymentController.cs

/// Return user payment methods ///

### Signature

public IHttpActionResult GetListPaymentMethods()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## PaymentController · GetPriceInfo

**HTTP:** GET  
**Route:** api/Payment/info-credit-card  
**Source:** PaymentController.cs

/// Get price info by product ///

### Signature

public IHttpActionResult GetPriceInfo()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## PaymentController · Przelewy

**HTTP:** POST  
**Route:** api/{controller}/Przelewy/{id}  
**Source:** PaymentController.cs

No XML summary found.

### Signature

public ActionResult Przelewy()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## PaymentController · StripeWebhook

**HTTP:** POST  
**Route:** api/Payment/webhook  
**Source:** PaymentController.cs

/// Stripe webhook endpoint. Verifies the event signature and, for confirmed service promotion payments, /// triggers the "ServicePromotion" push notification to the nearest potential clients. ///

### Signature

public IHttpActionResult StripeWebhook()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## PaymentController · UsePaymentIntent

**HTTP:** POST  
**Route:** api/Payment/use-payment-intent/{paymentIntentId}  
**Source:** PaymentController.cs

No XML summary found.

### Signature

public IHttpActionResult UsePaymentIntent(string paymentIntentId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| paymentIntentId | string paymentIntentId | Description not present in XML comments. |

---

## PresupuestoController · CancelPayment

**HTTP:** POST  
**Route:** api/Presupuesto/CancelPayment  
**Source:** PresupuestoController.cs

/// Cancel a not-yet-paid Presupuesto payment (apps abandoning /// PaymentSheet). Body: { paymentIntentId }. A succeeded /// intent is reported as paid and is never cancelled/refunded. ///

### Signature

public IHttpActionResult CancelPayment(PresupuestoConfirmPaymentRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | PresupuestoConfirmPaymentRequest request | Description not present in XML comments. |

---

## PresupuestoController · ConfirmPayment

**HTTP:** POST  
**Route:** api/Presupuesto/ConfirmPayment  
**Source:** PresupuestoController.cs

/// Confirm a Presupuesto payment after PaymentSheet completes. /// Body: { paymentIntentId, plan?, documentCount?, country?, /// companyEmail?, clientEmail?, documentNumber? }. /// Only a succeeded PaymentIntent bound by metadata to this /// provider, at the server price, returns 200 paid=true with /// the entitlement the apps use to release/send the document. /// Idempotent: confirming the same paid intent again returns /// the same paid entitlement. A not-yet-paid intent returns /// 402 paid=false, because the apps treat 2xx as paid. ///

### Signature

public IHttpActionResult ConfirmPayment(PresupuestoConfirmPaymentRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | PresupuestoConfirmPaymentRequest request | Description not present in XML comments. |

---

## PresupuestoController · CreatePaymentIntent

**HTTP:** POST  
**Route:** api/Presupuesto/CreatePaymentIntent  
**Source:** PresupuestoController.cs

/// Create a Stripe card PaymentIntent for a Presupuesto plan. /// Body: { plan: "INICIO"|"COMPLETO", documentCount?, country?, /// companyEmail, clientEmail, documentNumber?, trade? }. /// The amount/currency come from the server price catalogue or /// the matching docs.serviceapp.mobi Stripe Price, never from /// the client. Returns the PaymentSheet fields: /// { clientSecret, paymentIntentId, customerId, /// ephemeralKeySecret, publishableKey, amountMinor, currency, /// plan, documentCount, countryCode, productId, priceId }. ///

### Signature

public IHttpActionResult CreatePaymentIntent(PresupuestoCreatePaymentIntentRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | PresupuestoCreatePaymentIntentRequest request | Description not present in XML comments. |

---

## ProviderController · AcceptOrder

**HTTP:** POST  
**Route:** api/{controller}/AcceptOrder/{id}  
**Source:** ProviderController.cs

/// Akceptacja zlecenia przez wykonawce ///

### Signature

public IHttpActionResult AcceptOrder(OrderRequestBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | OrderRequestBase request | Description not present in XML comments. |

---

## ProviderController · AcceptanceCheckout

**HTTP:** POST  
**Route:** api/Provider/AcceptanceCheckout  
**Source:** ProviderController.cs

/// Start accepting an order (iOS/Android acceptance checkout). /// Already accepted or no acceptance fee: the order is accepted /// immediately. Fee required: a Stripe card PaymentIntent is created /// and returned; the order is NOT accepted until VerifyAcceptance /// confirms the payment. For BRL the apps may instead pay by PIX via /// POST /api/PixPayment/AcceptancePix. ///

### Signature

public IHttpActionResult AcceptanceCheckout(OrderRequestBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | OrderRequestBase request | Description not present in XML comments. |

---

## ProviderController · AcceptancePix

**HTTP:** POST  
**Route:** api/PixPayment/AcceptancePix  
**Source:** ProviderController.cs

/// Create a PIX payment for the acceptance fee (Brazil/BRL only). /// Returns the PIX copy-paste code; the apps then poll /// VerifyAcceptance with the original card acceptanceId, which also /// finds this succeeded PIX intent. The order is not accepted here. ///

### Signature

public IHttpActionResult AcceptancePix(AcceptancePixRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | AcceptancePixRequest request | Description not present in XML comments. |

---

## ProviderController · CancelAcceptance

**HTTP:** POST  
**Route:** api/Provider/CancelAcceptance  
**Source:** ProviderController.cs

/// Cancel a not-yet-paid acceptance payment. Never un-accepts an /// order that was already accepted. ///

### Signature

public IHttpActionResult CancelAcceptance(AcceptanceVerifyRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | AcceptanceVerifyRequest request | Description not present in XML comments. |

---

## ProviderController · GetAcceptedOrders

**HTTP:** GET  
**Route:** api/{controller}/GetAcceptedOrders/{id}  
**Source:** ProviderController.cs

/// Lista zleceń zaakceptowanych przez wykonawce ///

### Signature

public IHttpActionResult GetAcceptedOrders()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ProviderController · GetCompletedOrderDetails

**HTTP:** POST  
**Route:** api/{controller}/GetCompletedOrderDetails/{id}  
**Source:** ProviderController.cs

/// Szczegóły zakończonego zlecenia ///

### Signature

public IHttpActionResult GetCompletedOrderDetails(OrderRequestBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | OrderRequestBase request | Description not present in XML comments. |

---

## ProviderController · GetCompletedOrders

**HTTP:** GET  
**Route:** api/{controller}/GetCompletedOrders/{id}  
**Source:** ProviderController.cs

/// Lista zakończonych zleceń przez wykonawcę ///

### Signature

public IHttpActionResult GetCompletedOrders()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ProviderController · GetPendingOrderDetails

**HTTP:** POST  
**Route:** api/{controller}/GetPendingOrderDetails/{id}  
**Source:** ProviderController.cs

/// Pobieranie sczegółów zlecenia oczekującego na akceptacje wykonawcy ///

### Signature

public IHttpActionResult GetPendingOrderDetails(OrderRequestBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | OrderRequestBase request |  |

---

## ProviderController · GetPendingOrders

**HTTP:** GET  
**Route:** api/{controller}/GetPendingOrders/{id}  
**Source:** ProviderController.cs

/// Lista zleceń oczekujących na akceptacje wykonawcy ///

### Signature

public IHttpActionResult GetPendingOrders()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ProviderController · MarkOrderAsPaid

**HTTP:** POST  
**Route:** api/{controller}/MarkOrderAsPaid/{id}  
**Source:** ProviderController.cs

/// Mark order as paid ///

### Signature

public IHttpActionResult MarkOrderAsPaid(OrderRequestBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | OrderRequestBase request | Description not present in XML comments. |

---

## ProviderController · RejectOrder

**HTTP:** POST  
**Route:** api/{controller}/RejectOrder/{id}  
**Source:** ProviderController.cs

/// Odrzucenie zlecenia przez wykonawce ///

### Signature

public IHttpActionResult RejectOrder(OrderRequestBase request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | OrderRequestBase request | Description not present in XML comments. |

---

## ProviderController · VerifyAcceptance

**HTTP:** POST  
**Route:** api/Provider/VerifyAcceptance  
**Source:** ProviderController.cs

/// Confirm an acceptance payment. The order is accepted only when /// Stripe confirms the acceptance fee was truly paid (card intent, or /// the matching PIX intent for PIX payments). A pending payment /// returns 402 with status "pending" and paid=false, because the /// apps treat a 2xx verify response as paid/accepted. ///

### Signature

public IHttpActionResult VerifyAcceptance(AcceptanceVerifyRequest request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | AcceptanceVerifyRequest request | Description not present in XML comments. |

---

## RealEstateController · GetBasements

**HTTP:** POST  
**Route:** api/{controller}/GetBasements/{id}  
**Source:** RealEstateController.cs

/// Piwnica użytkownika ///

### Signature

public HttpResponseMessage GetBasements()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## RealEstateController · GetGarages

**HTTP:** POST  
**Route:** api/{controller}/GetGarages/{id}  
**Source:** RealEstateController.cs

/// Garaże użytkownika ///

### Signature

public HttpResponseMessage GetGarages()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## RealEstateController · GetLocals

**HTTP:** POST  
**Route:** api/{controller}/GetLocals/{id}  
**Source:** RealEstateController.cs

/// Mieszkania użytkownika ///

### Signature

public HttpResponseMessage GetLocals()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## RealEstateController · GetParkings

**HTTP:** POST  
**Route:** api/{controller}/GetParkings/{id}  
**Source:** RealEstateController.cs

/// Parkingi użytkowników ///

### Signature

public HttpResponseMessage GetParkings()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ReceptionistController · CancelSubscription

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/billing/cancel  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult CancelSubscription(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · CreateCheckout

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/billing/checkout  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult CreateCheckout(string tenantId, [FromBody] ReceptionistCheckoutRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| req | [FromBody] ReceptionistCheckoutRequest req | Description not present in XML comments. |

---

## ReceptionistController · CreateLiveToken

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/live-token  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public async Task<IHttpActionResult> CreateLiveToken(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · CreatePix

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/billing/pix  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult CreatePix(string tenantId, [FromBody] ReceptionistPixRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| req | [FromBody] ReceptionistPixRequest req | Description not present in XML comments. |

---

## ReceptionistController · GetForwarding

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/forwarding  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult GetForwarding(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · GetGoogleCalendarUrl

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/calendar/google/url  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult GetGoogleCalendarUrl(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · GetTenant

**HTTP:** GET  
**Route:** api/tenants/{tenantId}  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult GetTenant(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · GetUsage

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/billing/usage  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult GetUsage(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · ListBookings

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/bookings  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult ListBookings(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · ListCalls

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/calls  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult ListCalls(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · ListPlans

**HTTP:** GET  
**Route:** api/billing/plans  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult ListPlans([FromUri] string country = null)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| country | [FromUri] string country = null | Description not present in XML comments. |

---

## ReceptionistController · ListVoices

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/voices  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult ListVoices(string tenantId)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |

---

## ReceptionistController · ProvisionTenant

**HTTP:** POST  
**Route:** api/tenants/provision  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult ProvisionTenant([FromBody] ReceptionistProvisionRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| req | [FromBody] ReceptionistProvisionRequest req | Description not present in XML comments. |

---

## ReceptionistController · RegisterPushToken

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/push-token  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult RegisterPushToken(string tenantId, [FromBody] ReceptionistPushTokenRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| req | [FromBody] ReceptionistPushTokenRequest req | Description not present in XML comments. |

---

## ReceptionistController · SaveConfig

**HTTP:** PUT  
**Route:** api/tenants/{tenantId}/config  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult SaveConfig(string tenantId, [FromBody] ReceptionistConfigDto config)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| config | [FromBody] ReceptionistConfigDto config | Description not present in XML comments. |

---

## ReceptionistController · StripeWebhook

**HTTP:** POST  
**Route:** api/billing/stripe-webhook  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult StripeWebhook()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ReceptionistController · SubscribeNative

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/billing/subscribe-native  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult SubscribeNative(string tenantId, [FromBody] ReceptionistCheckoutRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| req | [FromBody] ReceptionistCheckoutRequest req | Description not present in XML comments. |

---

## ReceptionistController · TwilioIncomingVoice

**HTTP:** GET  
**Route:** api/receptionist/twilio/voice  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public HttpResponseMessage TwilioIncomingVoice()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ReceptionistController · UpdateCallStatus

**HTTP:** PATCH  
**Route:** api/tenants/{tenantId}/calls/{callId}  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult UpdateCallStatus(string tenantId, string callId, [FromBody] ReceptionistUpdateCallStatusRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| callId | string callId | Description not present in XML comments. |
| req | [FromBody] ReceptionistUpdateCallStatusRequest req | Description not present in XML comments. |

---

## ReceptionistController · VerifyForwarding

**HTTP:** GET  
**Route:** api/tenants/{tenantId}/forwarding/verify  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult VerifyForwarding(string tenantId, [FromUri] string since = null)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| since | [FromUri] string since = null | Description not present in XML comments. |

---

## ReceptionistController · VerifyPayment

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/billing/verify  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public IHttpActionResult VerifyPayment(string tenantId, [FromBody] ReceptionistVerifyPaymentRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| req | [FromBody] ReceptionistVerifyPaymentRequest req | Description not present in XML comments. |

---

## ReceptionistController · VoicePreview

**HTTP:** POST  
**Route:** api/tenants/{tenantId}/voice-preview  
**Source:** ReceptionistController.cs

No XML summary found.

### Signature

public async Task<HttpResponseMessage> VoicePreview(string tenantId, [FromBody] ReceptionistVoicePreviewRequest req)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| tenantId | string tenantId | Description not present in XML comments. |
| req | [FromBody] ReceptionistVoicePreviewRequest req | Description not present in XML comments. |

---

## RegisterController · AccountVerification

**HTTP:** POST  
**Route:** api/{controller}/AccountVerification/{id}  
**Source:** RegisterController.cs

/// Weryfikacja konta do rejestracji: WhatsApp (szablon authentication) jako pierwszy kanał, SMS jako fallback ///

### Signature

public IHttpActionResult AccountVerification(SMSVerification request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | SMSVerification request |  |

---

## RegisterController · CheckVerificationCode

**HTTP:** POST  
**Route:** api/{controller}/CheckVerificationCode/{id}  
**Source:** RegisterController.cs

/// Weryfikacja poprawności wpisanego kodu telefonu ///

### Signature

public IHttpActionResult CheckVerificationCode(SmsCodeVerification request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | SmsCodeVerification request |  |

---

## RegisterController · GetLoginExists

**HTTP:** POST  
**Route:** api/{controller}/GetLoginExists/{id}  
**Source:** RegisterController.cs

/// Weryfikacja czy dany login istnieje ///

### Signature

public IHttpActionResult GetLoginExists(RegisterModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RegisterModel request |  |

---

## RegisterController · RegisterCustomer

**HTTP:** POST  
**Route:** api/{controller}/RegisterCustomer/{id}  
**Source:** RegisterController.cs

/// Rejestracja użytkownika ///

### Signature

public async Task<IHttpActionResult> RegisterCustomer(RegisterModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RegisterModel request | request |

---

## RegisterController · RegisterCustomerInSql

**HTTP:** POST  
**Route:** api/{controller}/RegisterCustomerInSql/{id}  
**Source:** RegisterController.cs

No XML summary found.

### Signature

public IHttpActionResult RegisterCustomerInSql(RegisterModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RegisterModel request | Description not present in XML comments. |

---

## RegisterController · RegisterServiceProvider

**HTTP:** POST  
**Route:** api/{controller}/RegisterServiceProvider/{id}  
**Source:** RegisterController.cs

/// Rejestracja wykonawcy ///

### Signature

public async Task<IHttpActionResult> RegisterServiceProvider(RegisterServiceProviderModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RegisterServiceProviderModel request |  |

---

## RegisterController · RequestContacts

**HTTP:** POST  
**Route:** api/{controller}/RequestContacts/{id}  
**Source:** RegisterController.cs

/// Rejestracja kontaktow do powiadomienia sms/email ///

### Signature

public IHttpActionResult RequestContacts(RequestContactModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RequestContactModel request | request |

---

## ReportsController · FailureAdd

**HTTP:** GET  
**Route:** api/{controller}/FailureAdd/{id}  
**Source:** ReportsController.cs

/// Nowa awaria - zaczytanie wartości ///

### Signature

public ActionResult FailureAdd()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ReportsController · FailureAdd

**HTTP:** POST  
**Route:** api/{controller}/FailureAdd/{id}  
**Source:** ReportsController.cs

/// Nowa awaria - zapisanie danych ///

### Signature

public ActionResult FailureAdd(FailuresViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | FailuresViewModel model | model awaria |

---

## ReportsController · FailureEdit

**HTTP:** GET  
**Route:** api/{controller}/FailureEdit/{id}  
**Source:** ReportsController.cs

/// Zaczytanie wartości domyślnych dla wybranej awarri ///

### Signature

public ActionResult FailureEdit(Guid id)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| id | Guid id | Id awarii |

---

## ReportsController · FailureEdit

**HTTP:** POST  
**Route:** api/{controller}/FailureEdit/{id}  
**Source:** ReportsController.cs

/// Edycja awarii - zapisanie danych ///

### Signature

public ActionResult FailureEdit(FailuresViewModel model)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| model | FailuresViewModel model | model awarii |

---

## ReportsController · Report

**HTTP:** GET  
**Route:** api/{controller}/Report/{id}  
**Source:** ReportsController.cs

/// Raport - pobranie danych ///

### Signature

public ActionResult Report()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## ServiceController · GetPromotionRecipients

**HTTP:** GET  
**Route:** GetPromotionRecipients  
**Source:** ServiceController.cs

No XML summary found.

### Signature

public IHttpActionResult GetPromotionRecipients(double radius = 10, int? maxRecipients = null)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| radius | double radius = 10 | Description not present in XML comments. |
| maxRecipients | int? maxRecipients = null | Description not present in XML comments. |

---

## ServiceController · GetServiceProvider

**HTTP:** POST  
**Route:** api/{controller}/GetServiceProvider/{id}  
**Source:** ServiceController.cs

/// Szczegóły dostawcy usług ///

### Signature

public IHttpActionResult GetServiceProvider(ServiceProviderInputModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | ServiceProviderInputModel request |  |

---

## ServiceController · GetServiceProviderOpinions

**HTTP:** POST  
**Route:** api/{controller}/GetServiceProviderOpinions/{id}  
**Source:** ServiceController.cs

/// Lista opinii o wykonawcy ///

### Signature

public IHttpActionResult GetServiceProviderOpinions(UserModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | UserModel request |  |

---

## ServiceController · GetServiceProviders

**HTTP:** POST  
**Route:** api/{controller}/GetServiceProviders/{id}  
**Source:** ServiceController.cs

/// Lista zarejestrowanych firm świadczących usługi ///

### Signature

public IHttpActionResult GetServiceProviders(GetCompaniesModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | GetCompaniesModel request | request |

---

## ServiceController · GetServiceRequest

**HTTP:** POST  
**Route:** api/{controller}/GetServiceRequest/{id}  
**Source:** ServiceController.cs

/// Szczegóły zlecenia usługi ///

### Signature

public IHttpActionResult GetServiceRequest(GetServiceModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | GetServiceModel request |  |

---

## ServiceController · GetServices

**HTTP:** POST  
**Route:** api/{controller}/GetServices/{id}  
**Source:** ServiceController.cs

/// Lista typów usług ///

### Signature

public IHttpActionResult GetServices(TypeServiceModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | TypeServiceModel request | request |

---

## ServiceController · RegisterServiceRequest

**HTTP:** POST  
**Route:** api/{controller}/RegisterServiceRequest/{id}  
**Source:** ServiceController.cs

/// Rejestracja usługi ///

### Signature

public IHttpActionResult RegisterServiceRequest(RegisterServiceModel request)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| request | RegisterServiceModel request | request |

---

## ServiceController · Test

**HTTP:** GET  
**Route:** api/{controller}/Test/{id}  
**Source:** ServiceController.cs

/// Test access to this controller ///

### Signature

public IHttpActionResult Test()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## StudentsController · Delete

**HTTP:** UNSPECIFIED  
**Route:** api/Students/{userName:alpha}  
**Source:** StudentsController.cs

/// Delete student ///

### Signature

public HttpResponseMessage Delete(string userName)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| userName | string userName | Unique username |

---

## StudentsController · Get

**HTTP:** UNSPECIFIED  
**Route:** api/Students  
**Source:** StudentsController.cs

/// Get all students ///

### Signature

public IHttpActionResult Get()

### Parameters
| Name | Declaration | Description |
|---|---|---|
| *(none detected)* | | |

---

## StudentsController · Get

**HTTP:** UNSPECIFIED  
**Route:** api/Students/{userName:alpha}", Name = "GetStudentByUserName  
**Source:** StudentsController.cs

/// Get student ///

### Signature

public IHttpActionResult Get(string userName)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| userName | string userName | Unique username |

---

## StudentsController · Post

**HTTP:** UNSPECIFIED  
**Route:** api/Students  
**Source:** StudentsController.cs

/// Add new student ///

### Signature

public IHttpActionResult Post(Student student)

### Parameters
| Name | Declaration | Description |
|---|---|---|
| student | Student student | Student Model |

---
