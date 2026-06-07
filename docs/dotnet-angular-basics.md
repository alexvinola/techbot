# .NET y Angular — conceptos clave

## Dependency Injection en .NET

La inyección de dependencias (DI) es un patrón central en .NET.
En lugar de instanciar clases directamente, el contenedor de DI las gestiona.

```csharp
// Registro en Program.cs
builder.Services.AddScoped<IUserService, UserService>();
builder.Services.AddSingleton<IConfig, AppConfig>();
builder.Services.AddTransient<IEmailSender, SmtpEmailSender>();

// Uso en un controlador
public class UserController : ControllerBase
{
    private readonly IUserService _userService;

    public UserController(IUserService userService)
    {
        _userService = userService;
    }
}
```

### Ciclos de vida
- **Singleton**: una sola instancia para toda la app
- **Scoped**: una instancia por request HTTP
- **Transient**: nueva instancia cada vez que se inyecta

---

## Middleware en ASP.NET Core

El middleware es una cadena de componentes que procesan cada request.
Se configura en `Program.cs` con `app.Use...()`.

```csharp
app.UseAuthentication();   // primero autenticación
app.UseAuthorization();    // luego autorización
app.UseRouting();          // luego routing
app.MapControllers();      // finalmente los controladores
```

El orden importa — cada middleware puede cortocircuitar la cadena.

---

## Signals en Angular 17+

Signals es el nuevo sistema de reactividad de Angular, alternativa a RxJS para casos simples.

```typescript
import { signal, computed, effect } from '@angular/core';

// Crear un signal
const count = signal(0);

// Signal derivado (computed)
const doubled = computed(() => count() * 2);

// Efecto secundario
effect(() => {
  console.log(`Count cambió a: ${count()}`);
});

// Actualizar
count.set(5);       // reemplaza el valor
count.update(v => v + 1);  // transforma el valor actual
```

### Diferencia con RxJS
- Signals son síncronos y más simples para estado local
- RxJS sigue siendo mejor para streams de eventos y operaciones async complejas

---

## HttpClient en Angular

```typescript
import { HttpClient } from '@angular/common/http';
import { inject } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private http = inject(HttpClient);

  getUsers(): Observable<User[]> {
    return this.http.get<User[]>('/api/users');
  }

  createUser(user: Partial<User>): Observable<User> {
    return this.http.post<User>('/api/users', user);
  }
}
```

---

## Entity Framework Core — operaciones básicas

```csharp
// Consulta con filtro
var usuarios = await context.Users
    .Where(u => u.Activo)
    .OrderBy(u => u.Nombre)
    .ToListAsync();

// Insertar
context.Users.Add(new User { Nombre = "Juan", Email = "juan@hiberus.com" });
await context.SaveChangesAsync();

// Actualizar
var user = await context.Users.FindAsync(id);
user.Nombre = "Juan García";
await context.SaveChangesAsync();

// Eliminar
context.Users.Remove(user);
await context.SaveChangesAsync();
```

---

## CORS en ASP.NET Core

```csharp
// Program.cs
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAngular", policy =>
    {
        policy.WithOrigins("http://localhost:4200")
              .AllowAnyHeader()
              .AllowAnyMethod();
    });
});

app.UseCors("AllowAngular");
```

---

## Preguntas de prueba para TechBot

Usa estas para probar que funciona correctamente:

- ¿Cuáles son los ciclos de vida de DI en .NET?
- ¿Cómo funciona el middleware en ASP.NET Core?
- ¿Qué diferencia hay entre Signals y RxJS en Angular?
- ¿Cómo se hace una consulta con filtro en Entity Framework?
- ¿Cómo configuro CORS para Angular en .NET?
