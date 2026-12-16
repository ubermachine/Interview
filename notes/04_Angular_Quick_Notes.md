# 04. Angular Directives & Async RxJS

> **Source Gist:** [`Angular 1`](https://gist.github.com/ubermachine/743bc31a84bab82e8ace0874009e7e2f)

---

## 1. Directives in Angular

**Directives** in Angular are instructions that tell Angular how to manipulate the DOM (Document Object Model). They are used to change the appearance, behavior, or structure of HTML elements.

### Types of Directives in Angular

1. **Component Directives:**
   * Components are directives with a template (`@Component`).
   * They are the most common type of directive in Angular (e.g., `<app-root>` in `AppComponent`).
2. **Structural Directives:**
   * Change the DOM layout by adding, removing, or repeating elements.
   * Examples: `*ngIf` (conditionally adds/removes an element), `*ngFor` (repeats an element for each item in a list). *(In Angular 17+, you can also use built-in `@if` and `@for` control flow syntax without importing `CommonModule`.)*
3. **Attribute Directives:**
   * Change the appearance or behavior of an existing element.
   * Examples: `[ngStyle]` (dynamically apply inline styles), `[ngClass]` (dynamically add/remove CSS classes).

---

## 2. How to Create a Custom Directive (`HighlightDirective`)

You can create your own attribute directive to attach custom behavior to elements.

### Step 1: Generate the directive
```bash
ng generate directive highlight
```

### Step 2: Implement `[appHighlight]` cleanly with `Renderer2` and `@HostListener`
```typescript
import { Directive, ElementRef, HostListener, Renderer2, inject, input } from '@angular/core';

@Directive({
  selector: '[appHighlight]',
  standalone: true,
})
export class HighlightDirective {
  private readonly el = inject(ElementRef<HTMLElement>);
  private readonly renderer = inject(Renderer2);

  readonly color = input<string>('yellow', { alias: 'appHighlight' });

  @HostListener('mouseenter')
  onMouseEnter(): void {
    this.renderer.setStyle(this.el.nativeElement, 'background-color', this.color() || 'yellow');
  }

  @HostListener('mouseleave')
  onMouseLeave(): void {
    this.renderer.removeStyle(this.el.nativeElement, 'background-color');
  }
}
```

```html
<!-- Usage in template -->
<p appHighlight="lightyellow">Hover over me to highlight!</p>
```

---

## 3. Promises vs. Observables in Angular

In Angular, **Observables** and **Promises** are used to handle asynchronous operations such as HTTP requests:
* **Use Promises** for simple, **one-time** async operations (e.g., a single HTTP request or `async/await` helper).
* **Use Observables** for **complex or continuous** async operations (e.g., real-time data, event streams, search boxes with `debounceTime` + `switchMap`, and cancellable requests).

```typescript
import { HttpClient } from '@angular/common/http';
import { inject } from '@angular/core';
import { Observable, firstValueFrom, switchMap, debounceTime } from 'rxjs';

export class DemoService {
  private readonly http = inject(HttpClient);

  // Promise: simple one-time call
  getUserOnce(id: number): Promise<unknown> {
    return firstValueFrom(this.http.get(`/api/users/${id}`));
  }

  // Observable: continuous/cancellable search stream
  searchUsers(term$: Observable<string>): Observable<unknown> {
    return term$.pipe(
      debounceTime(300),
      switchMap((q) => this.http.get(`/api/users?q=${q}`))
    );
  }
}
```
