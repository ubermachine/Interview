# 04. Angular Directives & Async RxJS

> **Source Gist:** [`Angular 1`](https://gist.github.com/ubermachine/743bc31a84bab82e8ace0874009e7e2f)  
> **Scope:** Component, Structural, and Attribute Directives, Building a Custom `[appHighlight]` Directive Safely, and Promises vs. RxJS Observables.

---

## 1. Directives in Angular

**Directives** are classes that attach custom behavior, styling, or DOM layout transformations to elements in Angular templates.

### The 3 Types of Directives

| Type | What It Does | Classic Syntax | Modern Angular (17/18+) Note |
| :--- | :--- | :--- | :--- |
| **Component** | A directive with its own HTML template & styles (`@Component`) | `<app-root></app-root>` | Uses `standalone: true` (default in v19+) and Signals |
| **Structural** | Adds, removes, or repeats DOM nodes cleanly | `*ngIf`, `*ngFor`, `*ngSwitch` | Prefer built-in control flow `@if`, `@for (item of list; track item.id)`, `@switch` (zero directive imports, faster runtime) |
| **Attribute** | Modifies appearance or behavior of an existing element | `[ngStyle]`, `[ngClass]`, `[appHighlight]` | Prefer direct bindings `[class.active]="isSelected"` and `[style.color]="accent"` where simple |

```html
<!-- Modern Structural Control Flow + Attribute Binding -->
@if (orders().length > 0) {
  <ul>
    @for (order of orders(); track order.id) {
      <li [class.urgent]="order.isPriority" appHighlight="lightyellow">
        {{ order.reference }} — ₹{{ order.total }}
      </li>
    }
  </ul>
} @else {
  <p>No active orders found.</p>
}
```

---

## 2. Creating a Custom Attribute Directive (`[appHighlight]`)

Instead of mutating `elementRef.nativeElement.style` directly (which breaks SSR / Web Workers and creates tight DOM coupling), use **`Renderer2`** alongside Angular's signal **`input()`** and **`@HostListener`**.

### Step 1: Generate the Directive
```bash
ng generate directive directives/highlight
```

### Step 2: Implement Standalone `[appHighlight]`
```typescript
import { Directive, ElementRef, HostListener, Renderer2, inject, input } from '@angular/core';

@Directive({
  selector: '[appHighlight]',
  standalone: true,
})
export class HighlightDirective {
  private readonly el = inject(ElementRef<HTMLElement>);
  private readonly renderer = inject(Renderer2);

  // Supports <p appHighlight="palegreen"> or default gold when empty
  readonly highlightColor = input<string>('gold', { alias: 'appHighlight' });

  @HostListener('mouseenter')
  onMouseEnter(): void {
    const color = this.highlightColor() || 'gold';
    this.renderer.setStyle(this.el.nativeElement, 'background-color', color);
  }

  @HostListener('mouseleave')
  onMouseLeave(): void {
    this.renderer.removeStyle(this.el.nativeElement, 'background-color');
  }
}
```

---

## 3. Promises vs. RxJS Observables

Both handle asynchronous work, but they have fundamentally different execution models:

| Feature | `Promise<T>` | RxJS `Observable<T>` |
| :--- | :--- | :--- |
| **Execution** | **Eager** (starts running immediately when constructed) | **Lazy** (runs only when `.subscribe()` or `async` pipe subscribes) |
| **Emission Count** | Strictly **1 value** (resolve or reject once) | **0, 1, or many values** over time (streams, WebSockets, user input) |
| **Cancellation** | **Not natively cancellable** (requires external `AbortController`) | **Built-in cancellation** (`unsubscribe()`, `takeUntilDestroyed()`, `switchMap`) |
| **Operators** | `.then()` / `.catch()` / `async-await` | Rich pipeline (`debounceTime`, `switchMap`, `retry`, `catchError`) |

### When to Choose Which in Angular
* **Use `Promise` (`async/await`)** for one-shot imperative actions such as route guards returning a single check, modal confirmation results, or `firstValueFrom(httpCall$)`.
* **Use `Observable`** for HTTP calls inside components with cancellation/retries, live search typeaheads, router param streams, and WebSocket feeds.

```typescript
import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable, debounceTime, distinctUntilChanged, firstValueFrom, switchMap } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ProductSearchService {
  private readonly http = inject(HttpClient);

  // Observable stream: cancels stale HTTP requests automatically via switchMap
  searchAsStream(query$: Observable<string>): Observable<string[]> {
    return query$.pipe(
      debounceTime(300),
      distinctUntilChanged(),
      switchMap((term) => this.http.get<string[]>(`/api/products?q=${encodeURIComponent(term)}`))
    );
  }

  // Promise bridge: clean one-shot lookup when async/await is preferred
  getByIdOnce(id: string): Promise<string> {
    return firstValueFrom(this.http.get<string>(`/api/products/${id}`));
  }
}
```
