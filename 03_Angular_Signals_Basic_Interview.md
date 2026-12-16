# 03. Modern Angular (v16–v18+), Signals & RxJS: Basic & Screening Interview Guide

> **Target Audience:** Frontend Developers and Full-Stack Engineers preparing for Technical Screening Rounds, Standard Frontend Interviews, and Fast Topic Revision.  
> **Philosophy:** Direct answers, intuitive real-life mental models, clear plain English explanations, zero cognitive overload, and practical production tips.

---

## Table of Contents
- [The 60-Second Big Picture (Read This First)](#the-60-second-big-picture-read-this-first)
- [Part 1: Core Modern Angular & Signals Rapid Revision](#part-1-core-modern-angular--signals-rapid-revision)
  - [1.1 Standalone Components & Directives](#11-standalone-components--directives)
  - [1.2 Built-in Control Flow (@if, @for, @switch)](#12-built-in-control-flow-if-for-switch)
  - [1.3 Deferrable Views (@defer)](#13-deferrable-views-defer)
  - [1.4 Functional Dependency Injection via inject()](#14-functional-dependency-injection-via-inject)
  - [1.5 Angular Signals & The Reactive Trio](#15-angular-signals--the-reactive-trio)
  - [1.6 RxJS Flattening Operators](#16-rxjs-flattening-operators)
  - [1.7 Memory Leak Prevention & Teardown Mechanics](#17-memory-leak-prevention--teardown-mechanics)
  - [1.8 Change Detection Optimization (OnPush)](#18-change-detection-optimization-onpush)
  - [1.9 Functional Interceptors & Route Guards](#19-functional-interceptors--route-guards)
  - [1.10 Modern State Management with SignalStore](#110-modern-state-management-with-signalstore)
- [Part 2: Top 30 High-Frequency Angular Screening Questions & Answers](#part-2-top-30-high-frequency-angular-screening-questions--answers)

---

# The 60-Second Big Picture (Read This First)

Modern Angular (v16–v18+) dropped heavy boilerplate (`NgModule`, class guards, giant tree checks) in favor of **Standalone components**, **Signals**, and **functional APIs**:

| Pillar | Questions | Simple Idea to Remember |
| :--- | :--- | :--- |
| **1. Components & Lifecycle** | `Q1`, `Q3`–`Q5`, `Q16`–`Q17`, `Q28`–`Q29` | Load data in `ngOnInit`, clean up in `ngOnDestroy`, pass data with `input()`/`output()`/`model()`, use `@for (...; track id)`, and use `host: {}` instead of `@HostBinding`. |
| **2. Signals & Change Detection** | `Q2`, `Q8`, `Q14`–`Q15`, `Q20`–`Q21` | Signals hold current state and update only the exact DOM elements reading them. Always update signal arrays/objects immutably (`.update(...)` with spread), never `.push()`. |
| **3. RxJS, Forms & HTTP** | `Q6`, `Q9`–`Q13`, `Q18`–`Q19`, `Q27`, `Q30` | Use `switchMap` for search, `exhaustMap` for Submit, `takeUntilDestroyed()` so subscriptions don't leak, `HttpInterceptorFn` for JWT tokens, and `shareReplay({ refCount: true })`. |
| **4. Performance, SSR & Security** | `Q7`, `Q22`–`Q26` | Split heavy UI with `@defer (on viewport)`, sanitize HTML automatically against XSS, avoid direct `ElementRef` in SSR, and turn on `provideClientHydration()`. |

---

# Part 1: Core Modern Angular & Signals Rapid Revision

### 1.1 Standalone Components & Directives
Standalone components eliminate NgModule containers. Every component declares its own dependencies directly inside its `imports` array. This makes components self-contained, simpler to test, and enables dead-code elimination [tree-shaking] in modern bundlers.

### 1.2 Built-in Control Flow (@if, @for, @switch)
Modern Angular replaces structural directives (`*ngIf`, `*ngFor`) with compiler-level control blocks. The `@if` block handles branches natively, while `@for` mandates a tracking key [track] and offers an `@empty` block, eliminating wrapper allocations.

### 1.3 Deferrable Views (@defer)
Deferrable views split heavy component templates into separate JavaScript chunks. Angular loads these chunks lazily based on declarative browser triggers, including viewport visibility [viewport], user interaction [interaction], or browser idle time [idle].

### 1.4 Functional Dependency Injection via inject()
The `inject()` function resolves dependencies during class property initialization and functional route guards. It eliminates boilerplate constructors and resolves tokens within the active injection frame [injection context].

### 1.5 Angular Signals & The Reactive Trio
Signals provide fine-grained, synchronous reactivity. A `signal()` holds mutable state, `computed()` derives cached values lazily, and `effect()` schedules side effects on microtasks when dependencies change.

### 1.6 RxJS Flattening Operators
Higher-order observables require flattening strategies:
- `switchMap`: cancels stale in-flight requests, ideal for typeahead search.
- `mergeMap`: runs child streams concurrently in parallel, ideal for independent reads.
- `concatMap`: queues child streams in strict order, ideal for sequential writes.
- `exhaustMap`: ignores new emissions while active, ideal for login and submit buttons.

### 1.7 Memory Leak Prevention & Teardown Mechanics
Unclosed asynchronous subscriptions retain component references in memory. Modern Angular cleans them up automatically using `takeUntilDestroyed()`, `DestroyRef`, or declarative `toSignal()` bridges.

### 1.8 Change Detection Optimization (OnPush)
Default change detection checks the entire component tree on any asynchronous event. `ChangeDetectionStrategy.OnPush` prunes subtrees, re-checking only when input references change, signals update, or events fire inside the component.

### 1.9 Functional Interceptors & Route Guards
Angular replaces class-based middleware with lightweight functions (`HttpInterceptorFn`, `CanActivateFn`). They compose cleanly with `provideHttpClient(withInterceptors([...]))` and `provideRouter()`.

### 1.10 Modern State Management with SignalStore
NgRx SignalStore provides lightweight, modular state management. Each state slice is a signal; `computed` caches its result until an input changes. It eliminates actions and reducers while remaining fully tree-shakeable.

---

# Part 2: Top 30 High-Frequency Angular Screening Questions & Answers

## Q1: What are Angular component lifecycle hooks and what is their execution order?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Lifecycle hooks** means the deterministic sequence of methods Angular executes from component creation to DOM teardown.

**🗣️ Spoken answer (30–45 seconds)**
Angular runs component hooks in a clear order. **ngOnChanges** runs first whenever `@Input` properties change, followed once by **ngOnInit** where we fetch initial API data. **ngDoCheck** runs on change detection, then **ngAfterContentInit** runs after `<ng-content>` projects external content, and **ngAfterViewInit** runs once the template DOM and `@ViewChild` are ready. Finally, **ngOnDestroy** cleans up timers and unsubscribes. Never mutate parent bindings mid-render (**unidirectional data flow**).

**🎯 Terms the interviewer listens for**
- ⭐ **ngOnInit** — runs once after input validation completes
- ⭐ **ngOnChanges** — fires whenever bound input references mutate
- ⭐ **ngOnDestroy** — cleans resources before DOM teardown
- **ngAfterViewInit** — fires when template views render
- **Unidirectional data flow** — prevents updates during render cycles

**🧠 Memory hook**
Think of hotel guest check-in: register at desk, enter room, unpack luggage, inspect view, check out.

**💻 Code**
```typescript
// ❌ Bad: calling APIs inside constructor before @Input() values arrive
constructor(private http: HttpClient) { this.http.get('/users').subscribe(); }

// ✅ Good: exact lifecycle order from inputs to cleanup
export class UserCard implements OnChanges, OnInit, AfterContentInit, AfterViewInit, OnDestroy {
  ngOnChanges() { /* 1. Runs when @Input changes */ }
  ngOnInit() { this.userService.loadUsers(); /* 2. Initial API fetch */ }
  ngAfterContentInit() { /* 3. After <ng-content> projects */ }
  ngAfterViewInit() { /* 4. After template & ViewChild render */ }
  ngOnDestroy() { /* 5. Unsubscribe / clear timers */ }
}
```

**⚠️ Likely follow-up**
*Question:* Why avoid HTTP requests in the constructor?
*Answer:* Inputs are undefined in the constructor, and it tightly couples class creation with networking, breaking isolated unit tests.

**📊 Quick comparison**
| Hook | Timing | Purpose |
| :--- | :--- | :--- |
| `ngOnChanges` | Input reference changes | Validates bound data |
| `ngOnInit` | After first changes | Dispatches HTTP requests |
| `ngAfterViewInit` | Template view rendered | Initializes DOM widgets |
| `ngOnDestroy` | Before DOM removal | Cleans active subscriptions |

**🔬 Under the hood (optional)**
Angular compiles component templates into view definition nodes. The runtime traverses this tree top-down, invoking hooks at defined instruction boundaries.

---

## Q2: What is the difference between Angular Signals and RxJS Observables?
*Commonly asked at: Accenture, Capgemini, Infosys, Deloitte*

**⚡ One-line answer**
**Signal** means a synchronous reactive value holding state, while an Observable streams asynchronous events over time.

**🗣️ Spoken answer (30–45 seconds)**
A **Signal** holds synchronous UI state that always has a current value right now. When it changes, Angular uses **fine-grained reactivity** to update only the exact DOM spots reading it—skipping full tree checks. An **Observable** (unlike an eager, one-shot Promise) is a lazy async stream emitting multiple values over time—like HTTP calls, debounced search, or WebSockets—that you can transform with RxJS operators and unsubscribe from. Use **toSignal()** to bridge them cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **Signal** — synchronous reactive value notifying dependent readers
- ⭐ **Observable** — stream emitting asynchronous events over time
- ⭐ **toSignal()** — bridges observable streams into reactive signals
- **Push-pull graph** — efficient dependency notification and calculation
- **Fine-grained reactivity** — updates only affected DOM nodes

**🧠 Memory hook**
A signal is a whiteboard showing today's temperature; an observable is a live radio broadcast of weather updates.

**💻 Code**
```typescript
// ❌ Bad: manual subscription to manage value
user$.subscribe(u => {
  this.user = u;
});

// ✅ Good: declarative signal conversion without boilerplate
readonly user = toSignal(this.userService.user$);
```

**⚠️ Likely follow-up**
*Question:* When should you still use RxJS instead of Signals?
*Answer:* Use RxJS for event orchestration requiring time operators like debounce, switchMap cancellation, or multi-cast WebSocket streams.

**📊 Quick comparison**
| Feature | Signals | RxJS Observables |
| :--- | :--- | :--- |
| **Data model** | Current synchronous value | Asynchronous stream over time |
| **Initial value** | Always present synchronously | May emit lazily later |
| **Operators** | computed, effect | debounce, switchMap, retry |
| **Teardown** | Automatic graph cleanup | Unsubscribe or takeUntilDestroyed |

**🔬 Under the hood (optional)**
Signals use a push-pull reactive graph. When a signal updates, dirty flags push forward, and consumers pull fresh values only on read.

---

## Q3: How do you pass data between parent and child components using modern primitives?
*Commonly asked at: TCS, Cognizant, HCL, Accenture*

**⚡ One-line answer**
**Signal inputs** means reactive primitives like input(), output(), and model() synchronizing parent-child data and events.

**🗣️ Spoken answer (30–45 seconds)**
Parent-to-child passes data using `@Input()`—or modern **input()** and **input.required()** signals. Child-to-parent emits events upward using `@Output()` with `EventEmitter`—or modern **output()** without EventEmitter overhead. For two-way binding, **model()** creates a writable signal synced both ways. For sibling or unrelated components, use a shared `@Injectable({ providedIn: 'root' })` service with Signals or a `BehaviorSubject`.

**🎯 Terms the interviewer listens for**
- ⭐ **input()** — read-only signal input property from parent
- ⭐ **output()** — lightweight native event emitter to parent
- ⭐ **model()** — two-way synchronized writable signal between components
- **input.required()** — mandates property passing at compile time
- **Two-way binding** — synchronizes state across component boundaries

**🧠 Memory hook**
input() is a read-only glass display; output() is a service bell; model() is a walkie-talkie between parent and child.

**💻 Code**
```typescript
// ❌ Legacy decorators requiring manual ngOnChanges boilerplate
@Input() title = '';
@Output() saved = new EventEmitter<string>();

// ✅ Modern signal primitives: input(), output(), and two-way model()
readonly title = input.required<string>(); // Parent -> Child
readonly saved = output<string>();         // Child -> Parent
readonly count = model(0);                 // Two-way [(count)]
```

**⚠️ Likely follow-up**
*Question:* Can a child component write directly to an input() signal?
*Answer:* No. An InputSignal is strictly read-only; attempting to set it triggers a compile error. Use model() for writable bindings.

**📊 Quick comparison**
| Primitive | Direction | Mutability |
| :--- | :--- | :--- |
| `input()` | Parent to child | Read-only signal |
| `output()` | Child to parent | Event dispatcher |
| `model()` | Two-way sync | Writable signal |

**🔬 Under the hood (optional)**
The compiler transforms input() calls into SignalInput nodes, wiring parent bindings directly into the child component's reactive graph.

---

## Q4: What is the difference between ViewChild and ContentChild?
*Commonly asked at: Wipro, Infosys, Tech Mahindra, Capgemini*

**⚡ One-line answer**
**ViewChild** means querying internal template elements, while ContentChild queries external projected markup from ng-content.

**🗣️ Spoken answer (30–45 seconds)**
**ViewChild** accesses a child component or DOM element inside the component's *own* template, becoming available in `ngAfterViewInit`. **ContentChild** accesses external content projected from the parent via `<ng-content>` (**content projection**), so it resolves earlier in `ngAfterContentInit`. Modern Angular also gives you the **viewChild()** signal query, removing old static timing flags.

**🎯 Terms the interviewer listens for**
- ⭐ **ViewChild** — queries elements inside a component's own template
- ⭐ **ContentChild** — queries external elements projected via ng-content slots
- ⭐ **Content projection** — inserting external parent markup into component templates
- **viewChild()** — modern signal-based template DOM query primitive
- **ngAfterViewInit** — hook executing after template views render

**🧠 Memory hook**
ViewChild is inspecting the TV you bought inside your apartment; ContentChild is inspecting luggage brought by your guest.

**💻 Code**
```typescript
// ❌ Bad: reading ViewChild too early in ngOnInit (undefined!)
ngOnInit(): void { console.log(this.chart()); }

// ✅ Good: ViewChild queries own template; ContentChild queries <ng-content>
readonly chart = viewChild<ElementRef>('chartCanvas');     // Ready in ngAfterViewInit
readonly footer = contentChild<ElementRef>('dialogFooter'); // Ready in ngAfterContentInit
ngAfterContentInit() { this.footer()?.nativeElement; }
ngAfterViewInit() { this.chart()?.nativeElement; }
```

**⚠️ Likely follow-up**
*Question:* What happens if an element queried by ViewChild is hidden inside an @if block?
*Answer:* If the condition is false, ViewChild returns undefined. Signal-based viewChild() automatically emits the element whenever it renders.

**📊 Quick comparison**
| Query | Target | Hook Resolution |
| :--- | :--- | :--- |
| `ViewChild` | Internal template element | `ngAfterViewInit` |
| `ContentChild` | Projected `<ng-content>` element | `ngAfterContentInit` |
| `viewChild()` | Signal reactive element | Reactive signal value |

**🔬 Under the hood (optional)**
View queries traverse the component view hierarchy, while content queries traverse the light DOM nodes before projection into slots.

---

## Q5: What is the difference between structural directives and attribute directives?
*Commonly asked at: Cognizant, Accenture, TCS, Persistent*

**⚡ One-line answer**
**Structural directives** means directives modifying DOM layout by adding or removing elements, unlike attribute directives altering appearance.

**🗣️ Spoken answer (30–45 seconds)**
Directives tell Angular how to manipulate the DOM. **Structural directives** (`*ngIf`, `*ngFor`, or modern `@if`, `@for`) change DOM layout by adding or removing elements. **Attribute directives** (`ngClass`, `ngStyle`, or custom highlighters) change an existing element's appearance or behavior. Today, `@for` replaces `*ngFor` with a mandatory **track expression** (`track item.id`) and compiles directly to **ɵɵrepeater** instructions so lists update faster.

**🎯 Terms the interviewer listens for**
- ⭐ **Structural directives** — modify DOM layout by adding or removing elements
- ⭐ **Attribute directives** — alter appearance or behavior of existing elements
- ⭐ **track expression** — preserves DOM identity during list reconciliation loops
- **ɵɵrepeater** — compiler instruction for optimized list reconciliation
- **Control flow** — compiler-native blocks replacing structural directive overhead

**🧠 Memory hook**
A structural directive adds or knocks down a wall; an attribute directive paints that wall blue.

**💻 Code**
```html
<!-- ❌ Legacy unkeyed *ngFor recreates DOM rows on array updates -->
<div *ngFor="let item of items">{{ item.name }}</div>

<!-- ✅ Structural control flow (@if / @for with track) changes DOM layout -->
@if (items().length) {
  @for (item of items(); track item.id) {
    <!-- ✅ Attribute directives ([ngClass] / [ngStyle]) style existing elements -->
    <div [ngClass]="{ 'active': item.selected }" [ngStyle]="{ color: item.color }">{{ item.name }}</div>
  }
}
```

**⚠️ Likely follow-up**
*Question:* Why does modern @for mandate a track expression?
*Answer:* Tracking keys allow Angular's list diffing algorithm to match array items with DOM nodes, preventing expensive element destructions on reorders.

**📊 Quick comparison**
| Type | DOM Impact | Modern Syntax |
| :--- | :--- | :--- |
| **Structural** | Adds/removes elements | `@if`, `@for`, `@switch` |
| **Attribute** | Alters styling/behavior | `[class]`, custom directives |

**🔬 Under the hood (optional)**
Modern control flow lowers into native instructions like ɵɵconditional and ɵɵrepeater, bypassing directive class allocations completely.

---

## Q6: What is the difference between pure and impure pipes?
*Commonly asked at: Infosys, Deloitte, LTIMindtree, Wipro*

**⚡ One-line answer**
**Pure pipe** means a pipe executing only when input references change, caching results for identical values.

**🗣️ Spoken answer (30–45 seconds)**
Pipes transform data in templates—like `uppercase`, `currency`, `date`, or a custom `@Pipe` implementing `PipeTransform`. A **pure pipe** (the default) only reruns when its input value or object reference changes, using **memoization** to reuse the cached output. An **impure pipe** reruns on *every* change detection cycle—every click, scroll, or keystroke—causing UI lag. Prefer pure pipes or `computed()` signals.

**🎯 Terms the interviewer listens for**
- ⭐ **Pure pipe** — executes only on input primitive or reference changes
- ⭐ **Impure pipe** — executes during every change detection cycle indiscriminately
- ⭐ **Memoization** — caches computation outputs for identical input parameters
- **Change detection cycle** — dirty-checking pass traversing the component tree
- **Reference equality** — evaluating object identity using Object.is comparison

**🧠 Memory hook**
A pure pipe is an exam results board updated only on new scores; an impure pipe is a clock ticking continuously.

**💻 Code**
```typescript
// ❌ Bad: impure pipe runs on every change cycle
@Pipe({ name: 'filter', pure: false })
export class BadFilterPipe implements PipeTransform {
  transform(items: Item[]): Item[] { return items; }
}

// ✅ Good: pure pipe evaluates only on reference change
@Pipe({ name: 'format', pure: true })
export class GoodFormatPipe implements PipeTransform {
  transform(val: string): string { return val.trim(); }
}
```

**⚠️ Likely follow-up**
*Question:* Why is an array filter pipe considered an anti-pattern?
*Answer:* Pushing items to arrays does not change reference identity so pure pipes miss it, while impure pipes run on every keystroke, degrading performance.

**📊 Quick comparison**
| Pipe Type | Execution Frequency | Default Setting |
| :--- | :--- | :--- |
| **Pure** | Only on input reference changes | `pure: true` (default) |
| **Impure** | Every change detection cycle | `pure: false` |

**🔬 Under the hood (optional)**
The compiler assigns a transform cache slot to pure pipes, evaluating them only when the input argument pointer diverges from the cached pointer.

---

## Q7: Explain Dependency Injection in Angular: providedIn root vs component-level providers.
*Commonly asked at: TCS, Accenture, Capgemini, Infosys*

**⚡ One-line answer**
**Root provider** means an application-wide tree-shakeable singleton, whereas a component provider scopes instances to component lifecycles.

**🗣️ Spoken answer (30–45 seconds)**
Dependency Injection injects shared services into components via the constructor or `inject()`, using **hierarchical DI** up the component tree. Registering `@Injectable({ providedIn: 'root' })` creates one app-wide singleton and supports **tree-shaking** to drop unused services from the bundle. Declaring **component providers** (`providers: [MyStore]`) gives each component instance its own service that destroys automatically when the component closes—great for modal state.

**🎯 Terms the interviewer listens for**
- ⭐ **providedIn: 'root'** — registers an application-wide tree-shakeable singleton service
- ⭐ **Component providers** — scope service instances to a component lifecycle
- ⭐ **Hierarchical DI** — resolves tokens by traversing injector trees upward
- **ElementInjector** — injector associated with a specific DOM element
- **Tree-shaking** — bundler optimization stripping unreferenced registered services

**🧠 Memory hook**
Root provider is the building water tank shared by all; component provider is a personal water bottle in your desk drawer.

**💻 Code**
```typescript
// ❌ Bad: non-tree-shakeable module provider list
@NgModule({
  providers: [UserService]
})
export class AppModule {}

// ✅ Good: tree-shakeable root singleton declaration
@Injectable({ providedIn: 'root' })
export class UserService {}
```

**⚠️ Likely follow-up**
*Question:* What happens if both root and component declare the same service provider?
*Answer:* The component and its children resolve the component-level instance, shadowing the root singleton for that template branch.

**📊 Quick comparison**
| Provider Scope | Lifetime | Tree-Shakeable |
| :--- | :--- | :--- |
| `providedIn: 'root'` | Application lifecycle | Yes |
| `Component providers` | Component DOM lifetime | No |

**🔬 Under the hood (optional)**
Angular resolves dependencies by traversing the ElementInjector tree upward. If not found, it traverses the EnvironmentInjector hierarchy.

---

## Q8: What is Change Detection in Angular? Explain Default vs OnPush.
*Commonly asked at: Cognizant, Deloitte, Persistent, Capgemini*

**⚡ One-line answer**
**Change detection** means the process synchronizing component state with DOM views during asynchronous runtime events.

**🗣️ Spoken answer (30–45 seconds)**
**Change detection** keeps the view in sync with data after async events (tracked by `Zone.js` / `NgZone`). Default mode checks every component in the tree. The **OnPush strategy** skips clean branches and checks only when an `@Input` changes, a Signal updates, or a template event fires. You can use `ChangeDetectorRef.markForCheck()` (or `detectChanges()`) to trigger checks manually, and `ngZone.runOutsideAngular()` to skip automatic checks for heavy tasks.

**🎯 Terms the interviewer listens for**
- ⭐ **Change detection** — engine process synchronizing component state with DOM
- ⭐ **OnPush strategy** — skips clean component subtrees during change passes
- ⭐ **markForCheck()** — flags an OnPush component dirty for inspection
- **Zone.js** — monkey-patches browser APIs to notify Angular
- **Immutability** — creating new object references to trigger checks

**🧠 Memory hook**
Default is the colony watchman knocking on every single door; OnPush is the watchman checking only houses with delivery flags up.

**💻 Code**
```typescript
// ❌ Bad: Default checks this component on every click/scroll anywhere
@Component({ template: `{{ total() }}` })
export class SlowCartComp { total = () => 100; }

// ✅ Good: OnPush only checks on input/signal change, event, or markForCheck()
@Component({ changeDetection: ChangeDetectionStrategy.OnPush, template: `{{ total() }}` })
export class FastCartComp {
  readonly price = input(0);
  readonly total = computed(() => this.price() * 2);
}
```

**⚠️ Likely follow-up**
*Question:* How do you manually notify Angular to check an OnPush component?
*Answer:* Call `ChangeDetectorRef.markForCheck()` to mark the component and its ancestors dirty for the upcoming change detection pass.

**📊 Quick comparison**
| Strategy | Trigger Conditions | Performance |
| :--- | :--- | :--- |
| **Default** | Any asynchronous macro/microtask | High overhead |
| **OnPush** | New input, signal, or event | Optimized |

**🔬 Under the hood (optional)**
OnPush components have their ViewFlags checked. If no dirty bit is set, the runtime skips traversing that component and all its children.

---

## Q9: Explain RxJS flattening operators: switchMap, mergeMap, concatMap, and exhaustMap.
*Commonly asked at: TCS, Infosys, Accenture, Wipro*

**⚡ One-line answer**
**Flattening operators** means operators transforming higher-order observables into single streams according to specific concurrency rules.

**🗣️ Spoken answer (30–45 seconds)**
Handling a **higher-order observable**—a stream that emits other observables—requires explicit flattening strategies. The **switchMap** operator cancels pending in-flight requests when a new value arrives, making it ideal for search typeahead. The **mergeMap** operator runs child streams concurrently in parallel, suitable for independent bulk data fetching. The **concatMap** operator queues inner streams in strict sequential order, preserving write operations like banking transactions. Finally, exhaustMap ignores incoming triggers while active. In my project, switchMap eliminated search race conditions completely.

**🎯 Terms the interviewer listens for**
- ⭐ **switchMap** — cancels pending inner streams on new emissions
- ⭐ **mergeMap** — runs multiple inner streams concurrently in parallel
- ⭐ **concatMap** — queues inner streams in strict sequential order
- **exhaustMap** — ignores incoming emissions while inner stream runs
- **Higher-order observable** — an observable emitting inner observable streams

**🧠 Memory hook**
switchMap is changing TV channels; mergeMap is cooking multi-burner dishes; concatMap is supermarket billing; exhaustMap is an occupied restroom.

**💻 Code**
```typescript
// ❌ Bad: mergeMap in search causes out-of-order responses
search$.pipe(mergeMap(q => this.http.get(`/search?q=${q}`)));

// ✅ Good: pick flattening operator by concurrency rule
search$.pipe(switchMap(q => this.http.get(`/search?q=${q}`))); // Cancels stale search
bulkIds$.pipe(mergeMap(id => this.http.get(`/item/${id}`)));  // Runs all in parallel
writes$.pipe(concatMap(w => this.http.post('/save', w)));      // Strict sequential queue
submit$.pipe(exhaustMap(f => this.http.post('/pay', f)));      // Ignores double-clicks
```

**⚠️ Likely follow-up**
*Question:* Which operator would you choose for file uploads and why?
*Answer:* Use concatMap if uploads must finish in strict sequence, or mergeMap with a concurrency limit for parallel throughput.

**📊 Quick comparison**
| Operator | Concurrency Rule | Primary Use Case |
| :--- | :--- | :--- |
| `switchMap` | Cancels active inner stream | Typeahead search |
| `mergeMap` | Runs parallel concurrently | Independent reads |
| `concatMap` | Queues in sequential order | Financial transactions |
| `exhaustMap` | Ignores incoming while busy | Submit & login buttons |

**🔬 Under the hood (optional)**
Higher-order operators manage inner subscription references, handling inner completion signals and outer unsubscriptions according to operator policy.

---

## Q10: How do you implement lazy loading and functional route guards in modern Angular?
*Commonly asked at: Capgemini, Cognizant, Deloitte, TCS*

**⚡ One-line answer**
**Lazy loading** means downloading component code on demand, while functional guards protect routes using lightweight functions.

**🗣️ Spoken answer (30–45 seconds)**
Lazy loading loads feature modules or components only when needed (when a user visits that route), reducing initial bundle size. Using **loadComponent** downloads standalone components on demand via dynamic `import()`. To protect routes based on auth or roles, modern Angular replaces class guards with **CanActivateFn**—a lightweight function calling `inject()` that returns `true` or a **UrlTree** redirect cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **loadComponent** — lazily imports standalone component JavaScript chunks dynamically
- ⭐ **CanActivateFn** — functional route guard evaluating navigation access rules
- ⭐ **UrlTree** — router representation enabling atomic and safe redirects
- **Code splitting** — bundler optimization dividing bundles into route chunks
- **inject()** — resolves dependencies within functional guard execution frames

**🧠 Memory hook**
Lazy loading is ordering food courses sequentially; a functional guard is a restaurant host checking reservations before seating.

**💻 Code**
```typescript
// ✅ Functional route guard returning boolean or UrlTree redirect
export const authGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  return auth.isLoggedIn() ? true : inject(Router).createUrlTree(['/login']);
};

// ✅ Lazy-loaded standalone route protected by authGuard
export const routes: Routes = [
  { path: 'admin', canActivate: [authGuard],
    loadComponent: () => import('./admin/admin.component').then(m => m.AdminComponent) }
];
```

**⚠️ Likely follow-up**
*Question:* Why is returning a UrlTree preferred over calling router.navigate() inside a guard?
*Answer:* Returning a UrlTree executes an atomic redirect that avoids competing navigation lifecycles, preserving clean browser navigation history.

**📊 Quick comparison**
| Modern Routing Feature | Replaced Legacy Feature | Advantage |
| :--- | :--- | :--- |
| `loadComponent` | `loadChildren` with NgModule | Granular chunking |
| `CanActivateFn` | `CanActivate` class interface | Zero class boilerplate |
| `UrlTree` return | `router.navigate()` in guard | Atomic redirect |

**🔬 Under the hood (optional)**
When the router navigates, it executes guards inside the route EnvironmentInjector before resolving the lazy-loaded chunk promise.

---

## Q11: Explain Reactive Forms vs Template-Driven Forms and custom validation.
*Commonly asked at: Infosys, Wipro, TCS, Accenture*

**⚡ One-line answer**
**Reactive Forms** means programmatic form models defined in TypeScript, whereas Template-Driven Forms rely on template directives.

**🗣️ Spoken answer (30–45 seconds)**
Template-driven forms use `ngModel` directives in HTML—simple for basic forms, where Angular handles binding and validation in the template. Reactive forms build the model in TypeScript using **FormControl**, **FormGroup**, and **ValidatorFn** functions (pure functions returning error maps or `null`). Reactive forms scale better for complex forms, giving synchronous access, compile-time type safety, and direct unit testability.

**🎯 Terms the interviewer listens for**
- ⭐ **FormControl** — tracks individual input field value and validation
- ⭐ **FormGroup** — aggregates collections of form controls into objects
- ⭐ **ValidatorFn** — pure function returning validation error maps or null
- **AsyncValidatorFn** — asynchronous validator returning observable validation status
- **Typed forms** — provides compile-time type safety across form trees

**🧠 Memory hook**
Reactive forms are an architect's blueprint drawn on paper; template forms are assembling a tent directly on site.

**💻 Code**
```typescript
// ❌ Template-driven: HTML-bound [(ngModel)], harder to unit test at scale
// <input name="username" [(ngModel)]="username" required>

// ✅ Reactive Forms: FormGroup + typed FormControl + custom ValidatorFn in TS
const noSpaces: ValidatorFn = c => (c.value?.includes(' ') ? { spaces: true } : null);
form = new FormGroup({
  username: new FormControl('', { nonNullable: true, validators: [Validators.required, noSpaces] })
});
```

**⚠️ Likely follow-up**
*Question:* What is the difference between setValue() and patchValue()?
*Answer:* setValue() enforces strict object structure and throws an error if any field is missing; patchValue() updates partial properties safely.

**📊 Quick comparison**
| Feature | Reactive Forms | Template-Driven Forms |
| :--- | :--- | :--- |
| **Model setup** | Programmatic in TypeScript | Declarative in template |
| **Data flow** | Synchronous | Asynchronous |
| **Type safety** | Strict compile-time typing | Loose template typing |
| **Testability** | Unit testable without DOM | Requires DOM rendering |

**🔬 Under the hood (optional)**
Form controls extend AbstractControl, maintaining status flags like VALID, INVALID, DIRTY, and TOUCHED, emitting changes on valueChanges observables.

---

## Q12: How do HTTP Interceptors work in modern Angular and how do you inject JWT tokens?
*Commonly asked at: Cognizant, Capgemini, Accenture, Persistent*

**⚡ One-line answer**
**HttpInterceptorFn** means a functional middleware that intercepts, clones, and attaches headers to outgoing HTTP requests.

**🗣️ Spoken answer (30–45 seconds)**
HTTP Interceptors modify outgoing HTTP requests globally—for example attaching auth tokens or logging errors. Modern Angular uses **HttpInterceptorFn**, registered via `provideHttpClient()`. Because `HttpRequest` is immutable, you use **request cloning** (`req.clone()`) to set the `Authorization: Bearer` **JWT bearer token** header. Then pass `next(clonedReq)` and pipe `catchError` to handle `401` errors centrally across the app.

**🎯 Terms the interviewer listens for**
- ⭐ **HttpInterceptorFn** — functional middleware intercepting and transforming HTTP traffic
- ⭐ **Request cloning** — creating immutable request copies with modified headers
- ⭐ **JWT bearer token** — authorization credential attached to secure API calls
- **withInterceptors** — registers functional interceptors within HTTP client configuration
- **HttpHandlerFn** — forwards modified requests down the interceptor chain

**🧠 Memory hook**
An HTTP interceptor is a postal clerk stamping a security seal onto every outgoing envelope before shipping.

**💻 Code**
```typescript
// ✅ Modern functional interceptor cloning request to attach JWT token
export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const token = inject(AuthService).getToken();
  const authReq = token ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } }) : req;
  return next(authReq);
};

// ✅ Registered once in app.config.ts (replaces legacy HTTP_INTERCEPTORS)
provideHttpClient(withInterceptors([authInterceptor]));
```

**⚠️ Likely follow-up**
*Question:* Why must you clone an HttpRequest instead of modifying headers directly?
*Answer:* HttpRequest objects are immutable to allow safe retries and avoid race conditions when multiple interceptors inspect the same request.

**📊 Quick comparison**
| Interceptor Style | Registration | Boilerplate |
| :--- | :--- | :--- |
| **Class-based** | `HTTP_INTERCEPTORS` multi-token | High class ceremony |
| **Functional** | `withInterceptors([fn])` | Minimal composable function |

**🔬 Under the hood (optional)**
Functional interceptors chain as an onion-style pipeline. The final handler invokes the platform XMLHttpRequest or Fetch backend.

---

## Q13: What causes memory leaks in Angular applications and how do you prevent them?
*Commonly asked at: TCS, Infosys, Deloitte, Wipro*

**⚡ One-line answer**
**Memory leak** means retaining unreleased object references in memory, preventing garbage collection of destroyed component trees.

**🗣️ Spoken answer (30–45 seconds)**
Memory leaks happen when unclosed RxJS subscriptions, event listeners, or timers hold references to destroyed components, keeping a **detached DOM tree** in memory. Traditionally we unsubscribe inside `ngOnDestroy`. Modern Angular automates this with **takeUntilDestroyed()**, which unsubscribes as soon as the component destroys. For manual timers or listeners, inject **DestroyRef** and register cleanup via `onDestroy()`.

**🎯 Terms the interviewer listens for**
- ⭐ **takeUntilDestroyed()** — operator unsubscribing streams automatically on component destruction
- ⭐ **DestroyRef** — injectable coordinator registering cleanup callbacks on teardown
- ⭐ **Detached DOM tree** — uncollected DOM nodes retained by active closures
- **toSignal()** — bridges observables to signals with automatic teardown
- **Garbage collection** — runtime process reclaiming memory of unreachable objects

**🧠 Memory hook**
An unclosed subscription is an ongoing magazine subscription delivering to an empty house after you move away.

**💻 Code**
```typescript
// ❌ Bad: unmanaged subscription leaks component reference
ngOnInit(): void {
  this.userService.data$.subscribe();
}

// ✅ Good: automatic teardown tied to injection context
private readonly data = toSignal(this.userService.data$);
```

**⚠️ Likely follow-up**
*Question:* Do HTTP requests from HttpClient cause memory leaks if left unsubscribed?
*Answer:* HttpClient observables emit once and complete automatically, releasing references; however, uncompleted responses can still execute on unmounted components.

**📊 Quick comparison**
| Teardown Approach | Lifecycle Anchor | Boilerplate |
| :--- | :--- | :--- |
| `takeUntilDestroyed()` | Current `DestroyRef` | Zero manual hooks |
| `toSignal()` | Injection context | Built-in teardown |
| `AsyncPipe` | Template DOM lifetime | Automatic |
| `ngOnDestroy` manual | Component teardown | High manual risk |

**🔬 Under the hood (optional)**
When an outer observable retains an inner subscriber callback referencing `this`, the V8 engine marks the entire component closure reachable.

---

## Q14: What is the exact difference between signal, computed, and effect?
*Commonly asked at: Accenture, Cognizant, Capgemini, Infosys*

**⚡ One-line answer**
**Signal** means a writable reactive value, computed derives memoized values, and effect runs reactive side effects.

**🗣️ Spoken answer (30–45 seconds)**
The signals trio powers fine-grained reactivity. The **signal()** primitive holds writable state updated via set() or update(). The **computed()** primitive defines a lazily evaluated memoized derivation that recomputes only when read and its dependencies have updated. The **effect()** primitive executes reactive side effects like logging or DOM manipulation, scheduled asynchronously on microtasks. To avoid infinite loops, developers should not mutate state inside effects. In my project, replacing manual state derivation with computed signals removed twenty redundant subscription calculations.

**🎯 Terms the interviewer listens for**
- ⭐ **signal()** — writable reactive state container primitive holding values
- ⭐ **computed()** — lazily evaluated memoized derived signal calculation
- ⭐ **effect()** — microtask-scheduled consumer executing reactive side effects
- **Push-pull graph** — reactive DAG propagating dirty flags and pulling
- **Reactive context** — execution scope tracking accessed signal producers dynamically

**🧠 Memory hook**
signal is an Excel number cell; computed is an Excel formula cell; effect is an email alert sent when totals change.

**💻 Code**
```typescript
// ❌ Bad: using effect to calculate derived state
effect(() => {
  this.total.set(this.qty() * this.price());
}, { allowSignalWrites: true });

// ✅ Good: pure declarative derived state with computed
readonly total = computed(() => this.qty() * this.price());
```

**⚠️ Likely follow-up**
*Question:* Can a computed signal write to another signal?
*Answer:* No. Computed expressions must remain pure read-only derivations with zero side effects; mutating state inside them throws an error.

**📊 Quick comparison**
| Primitive | Writable | Evaluation | Primary Purpose |
| :--- | :--- | :--- | :--- |
| `signal()` | Yes (`.set`, `.update`) | Immediate | State storage |
| `computed()` | No (Read-only) | Lazy on read | Derived state |
| `effect()` | No (Side effect) | Microtask queue | DOM sync, logging |

**🔬 Under the hood (optional)**
Computed nodes track producer versions. On read, if all upstream producer versions match cached versions, the memoized value returns immediately.

---

## Q15: Why is mutating a Signal array directly with push an anti-pattern?
*Commonly asked at: TCS, Wipro, Tech Mahindra, Capgemini*

**⚡ One-line answer**
**Signal immutability** means signals require new object references to notify consumers, which direct array mutations fail to provide.

**🗣️ Spoken answer (30–45 seconds)**
Angular Signals determine state changes using **Object.is**—an equality algorithm comparing previous and new values by reference. Calling array.push() mutates array contents in place without altering the underlying memory pointer. Because references match, the signal considers the value unchanged and cancels consumer notifications. Instead, developers must perform an **immutable update**—returning a brand-new array reference via the **update()** method using spread operators. In my project, enforcing immutable signal updates fixed missing shopping cart item re-renders.

**🎯 Terms the interviewer listens for**
- ⭐ **Object.is** — equality algorithm evaluating whether signal values changed
- ⭐ **update()** — method modifying signal values via pure transformations
- ⭐ **Immutable update** — producing fresh object references without in-place mutation
- **Reference equality** — comparing memory addresses to determine value changes
- **Dirty marking** — flagging downstream reactive consumers for view re-evaluation

**🧠 Memory hook**
Direct array push is writing a note inside an old book; immutable update is publishing a new edition with a fresh cover.

**💻 Code**
```typescript
// ❌ Bad: in-place mutation does not change reference
this.items().push(newItem);
// UI fails to update!

// ✅ Good: update returns a brand-new array reference
this.items.update(list => [...list, newItem]);
```

**⚠️ Likely follow-up**
*Question:* How can you supply a custom equality comparison function to a signal?
*Answer:* Pass an options object with an equal function: `signal(value, { equal: (a, b) => customComparison(a, b) })`.

**📊 Quick comparison**
| Mutation Style | Reference Identity | Signal Notification |
| :--- | :--- | :--- |
| `.push()` | Unchanged (`prev === next`) | Dropped (No UI update) |
| `.update([...list])` | New reference (`prev !== next`) | Emitted (UI updates) |

**🔬 Under the hood (optional)**
Signal nodes execute `equal(prevValue, nextValue)`. If true, the node returns without bumping its version or dirtying downstream consumers.

---

## Q16: What causes ExpressionChangedAfterItHasBeenCheckedError and how do you fix it?
*Commonly asked at: Infosys, Deloitte, Cognizant, TCS*

**⚡ One-line answer**
**ExpressionChangedError** means a binding value changed during the development verification pass after change detection finished.

**🗣️ Spoken answer (30–45 seconds)**
This dev-only error enforces **unidirectional data flow**, meaning parent values must flow down without child components mutating them mid-render. Right after rendering, Angular runs a second **verification pass** in dev mode to confirm nothing changed behind its back. Changing a parent property inside **ngAfterViewInit** breaks that rule and throws the error. Moving the update to `ngOnInit` or using Signals fixes it cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **Unidirectional data flow** — rule stating data must flow strictly downward
- ⭐ **Verification pass** — development-only second check ensuring binding value stability
- ⭐ **ngAfterViewInit** — lifecycle hook frequently causing late binding mutations
- **queueMicrotask()** — schedules state updates into the next microtask
- **ChangeDetectorRef** — service controlling manual change detection execution cycles

**🧠 Memory hook**
It is like a bill inspector approving your grocery invoice, only for a cashier to add an item immediately after signing.

**💻 Code**
```typescript
// ❌ Bad: mutating parent property after view is checked
ngAfterViewInit(): void {
  this.parent.title = 'Updated';
}

// ✅ Good: update state via microtask or signal
ngAfterViewInit(): void {
  queueMicrotask(() => this.parent.title.set('Updated'));
}
```

**⚠️ Likely follow-up**
*Question:* Does ExpressionChangedAfterItHasBeenCheckedError ever throw in production builds?
*Answer:* No. The second verification pass runs only in development mode to catch unstable bindings and race conditions before deployment.

**📊 Quick comparison**
| Environment | Verification Pass | Error Thrown |
| :--- | :--- | :--- |
| **Development** | Runs second check pass | Yes (fails fast) |
| **Production** | Disabled for performance | No (silent inconsistency) |

**🔬 Under the hood (optional)**
In debug mode, `ApplicationRef.tick()` runs `checkAndUpdate()` followed by a second `checkNoChangesNode()` sweep to verify binding equality.

---

## Q17: What is the difference between ViewChild static true and static false?
*Commonly asked at: Wipro, TCS, Accenture, HCL*

**⚡ One-line answer**
**Static resolution** means resolving ViewChild queries before change detection in ngOnInit rather than after rendering in ngAfterViewInit.

**🗣️ Spoken answer (30–45 seconds)**
The static option determines query resolution timing. Setting **static: true** instructs Angular to resolve the query before change detection runs, making the element available in ngOnInit. However, this works only if the target is always present in the template. When elements sit inside conditional blocks, developers must use **static: false**—resolving the element after rendering in ngAfterViewInit. Modern Angular replaces both with **viewChild()**—a signal-based query that reactively updates whenever elements appear. In my project, viewChild signals simplified canvas initializations.

**🎯 Terms the interviewer listens for**
- ⭐ **static: true** — resolves query before change detection in ngOnInit
- ⭐ **static: false** — resolves query after template rendering in ngAfterViewInit
- ⭐ **viewChild()** — modern signal-based query primitive handling dynamic rendering
- **Conditional DOM** — template elements wrapped inside @if structural blocks
- **ElementRef** — wrapper granting direct access to native DOM

**🧠 Memory hook**
static: true is checking your luggage before boarding; static: false is collecting luggage at the arrivals carousel after landing.

**💻 Code**
```typescript
// ❌ Bad: static: true on conditional @if element is undefined in ngOnInit
@ViewChild('modal', { static: true }) badModal!: ElementRef;

// ✅ Legacy static: false resolves after view init in ngAfterViewInit
@ViewChild('modal', { static: false }) legacyModal?: ElementRef;

// ✅ Modern Angular: viewChild() signal tracks dynamic @if elements automatically
readonly modal = viewChild<ElementRef>('modal');
```

**⚠️ Likely follow-up**
*Question:* When should you still use static: true in legacy code?
*Answer:* Use it only when you need to configure form controls or third-party adapters in ngOnInit before view rendering.

**📊 Quick comparison**
| Configuration | Available In | Works Inside @if |
| :--- | :--- | :--- |
| `{ static: true }` | `ngOnInit` | No |
| `{ static: false }` | `ngAfterViewInit` | Yes |
| `viewChild()` signal | Reactively on render | Yes |

**🔬 Under the hood (optional)**
Static queries resolve during component view creation, whereas dynamic queries re-run during embedded view container updates.

---

## Q18: How do forkJoin, combineLatest, and withLatestFrom differ?
*Commonly asked at: Cognizant, Infosys, Deloitte, Capgemini*

**⚡ One-line answer**
**Combination operators** means RxJS operators joining multiple streams using distinct emission and completion rules.

**🗣️ Spoken answer (30–45 seconds)**
To call multiple APIs concurrently, choose based on when you need results. **forkJoin** runs independent APIs in parallel (like `Promise.all`) and emits once when all of them complete. **combineLatest** emits an array of latest values whenever *any* source emits—useful when one stream depends on another. **withLatestFrom** samples secondary streams only when its primary stream emits.

**🎯 Terms the interviewer listens for**
- ⭐ **forkJoin** — waits for all source streams to complete
- ⭐ **combineLatest** — emits latest values whenever any source stream updates
- ⭐ **withLatestFrom** — samples secondary streams only when master stream emits
- **Completion requirement** — condition where streams must close before emitting
- **Cold observable** — stream initiating execution upon receiving a subscription

**🧠 Memory hook**
forkJoin is waiting for all team members to arrive before leaving; combineLatest is updating a score display whenever anyone scores.

**💻 Code**
```typescript
// ❌ Bad: nested sequential calls delay startup
this.getUsers().subscribe(() => this.getOrders().subscribe());

// ✅ forkJoin: runs in parallel and emits once when ALL complete
forkJoin({ users: this.getUsers(), orders: this.getOrders() }).subscribe();

// ✅ combineLatest: emits whenever ANY stream updates (after each emitted once)
combineLatest([this.filter$, this.page$]).subscribe(([f, p]) => this.load(f, p));
```

**⚠️ Likely follow-up**
*Question:* What happens if one source stream inside forkJoin throws an error?
*Answer:* The entire forkJoin operation aborts immediately and errors out, dropping values from any other completed sibling streams.

**📊 Quick comparison**
| Operator | Trigger Condition | Requires Completion |
| :--- | :--- | :--- |
| `forkJoin` | All sources complete | Yes |
| `combineLatest` | Any source emits new value | No |
| `withLatestFrom` | Master stream emits | No |

**🔬 Under the hood (optional)**
forkJoin buffers the latest emission of each stream. When its completion countdown hits zero, it emits the aggregated array and completes.

---

## Q19: What is the difference between Subject, BehaviorSubject, and ReplaySubject?
*Commonly asked at: TCS, Accenture, LTIMindtree, Persistent*

**⚡ One-line answer**
**Subject** means a multicast observable, whereas BehaviorSubject requires seed values and ReplaySubject replays buffered histories.

**🗣️ Spoken answer (30–45 seconds)**
A plain Observable is cold—it starts fresh per subscriber. A **Subject** is hot—it shares one stream across multiple subscribers and lets you emit values manually with `.next()`, keeping zero history. A **BehaviorSubject** requires a starting value, holds the current value, and sends it immediately to new subscribers. A **ReplaySubject** buffers the last N values. Today, Signals handle most BehaviorSubject state cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **Subject** — multicast observable emitting only future values to subscribers
- ⭐ **BehaviorSubject** — holds current value and replays seed value
- ⭐ **ReplaySubject** — replays specified buffer of historical values to late subscribers
- **Multicasting** — sharing a single execution among multiple downstream observers
- **getValue()** — synchronously reads the current value of BehaviorSubject

**🧠 Memory hook**
Subject is live radio; BehaviorSubject is a digital clock showing current time; ReplaySubject is DVR recording past shows.

**💻 Code**
```typescript
// ❌ Subject: emits only future values (late subscriber misses 'Alex')
const s$ = new Subject<string>(); s$.next('Alex');

// ✅ BehaviorSubject: needs seed value, immediately gives latest to late subscribers
const user$ = new BehaviorSubject<string>('Guest'); user$.next('Alex');

// ✅ ReplaySubject(2): buffers last 2 values with no initial seed required
const log$ = new ReplaySubject<string>(2);
```

**⚠️ Likely follow-up**
*Question:* Why prefer Signals over BehaviorSubject for component state in modern Angular?
*Answer:* Signals require no manual unsubscription, provide glitch-free computed derivations, and trigger fine-grained zoneless change detection natively.

**📊 Quick comparison**
| Subject Type | Requires Initial Value | Late Subscriber Receives |
| :--- | :--- | :--- |
| `Subject` | No | Future emissions only |
| `BehaviorSubject` | Yes | Most recent value |
| `ReplaySubject(n)` | No | Past `n` emitted values |

**🔬 Under the hood (optional)**
BehaviorSubject overrides `_subscribe` to call `next()` immediately with its internal `_value` buffer before registering the observer.

---

## Q20: How do you share state between unrelated components using modern Angular?
*Commonly asked at: Infosys, Cognizant, Capgemini, Deloitte*

**⚡ One-line answer**
**Signal state service** means an injectable singleton holding writable signals and exposing read-only signals to components.

**🗣️ Spoken answer (30–45 seconds)**
To share data between sibling or unrelated components, use a shared **injectable service** with `providedIn: 'root'`. Keep writable signals (or a `BehaviorSubject`) private inside the service and expose read-only views using **asReadonly()** plus derived **computed()** signals. For large global state needing Store, Actions, Reducers, and Effects, use NgRx or NgRx SignalStore.

**🎯 Terms the interviewer listens for**
- ⭐ **Injectable service** — singleton class distributing state across independent components
- ⭐ **asReadonly()** — restricts writable signals to read-only views for consumers
- ⭐ **computed()** — derives cached state automatically across the application
- **providedIn: 'root'** — declares application-wide tree-shakeable singleton services
- **SignalStore** — modern NgRx state management library built on signals

**🧠 Memory hook**
A shared state service is a central bank vault; components can check their balance anytime, but only teller methods can update funds.

**💻 Code**
```typescript
// ❌ Bad: exposing writable BehaviorSubject publicly
public count$ = new BehaviorSubject(0);

// ✅ Good: private writable signal with public read-only view
private readonly _cart = signal<CartItem[]>([]);
readonly cart = this._cart.asReadonly();
```

**⚠️ Likely follow-up**
*Question:* What is the risk of exposing a writable signal directly from a shared service?
*Answer:* Any consuming component could mutate state arbitrarily using `.set()`, bypassing business validation and breaking predictable state management.

**📊 Quick comparison**
| Pattern | Boilerplate | Auto-Teardown |
| :--- | :--- | :--- |
| **Signal Service** | Minimal | Automatic |
| **BehaviorSubject Service** | Moderate | Requires unsubscribe |
| **Classic NgRx Store** | High | Automatic via selectors |

**🔬 Under the hood (optional)**
When an injected signal updates, Angular marks only the components whose templates read that signal dirty, avoiding broad tree checks.

---

## Q21: What is the purpose of untracked inside an effect or computed signal?
*Commonly asked at: TCS, Accenture, Cognizant, Wipro*

**⚡ One-line answer**
**untracked()** means reading a signal's value without registering it as a reactive dependency in the current context.

**🗣️ Spoken answer (30–45 seconds)**
Whenever you read a signal inside a **reactive context** like `effect()` or `computed()`, Angular automatically tracks it as a dependency and re-runs whenever that signal changes. Wrapping a read in **untracked()** grabs the current value *without* subscribing to future changes. That prevents an infinite **circular dependency** loop when logging or saving state. We used `untracked()` inside effects to read the current user ID without re-triggering on profile edits.

**🎯 Terms the interviewer listens for**
- ⭐ **untracked()** — reads signal values without establishing reactive dependency edges
- ⭐ **Reactive context** — execution scope tracking accessed signal dependencies dynamically
- ⭐ **Circular dependency** — recursive loop caused by reciprocal signal updates
- **Dynamic tracking** — automatically registering dependencies during branch execution
- **effect()** — microtask-scheduled reactive consumer executing side effects

**🧠 Memory hook**
untracked is like glancing at the wall clock while cooking without setting an alarm for every second.

**💻 Code**
```typescript
// ❌ Bad: effect re-runs whenever logCounter updates
effect(() => {
  console.log(this.user(), this.logCount());
});

// ✅ Good: reads logCount without tracking dependencies
effect(() => {
  console.log(this.user(), untracked(() => this.logCount()));
});
```

**⚠️ Likely follow-up**
*Question:* What happens if you mutate a signal inside an untracked block?
*Answer:* Mutating signals inside untracked does not prevent notification propagation down the graph; it only excludes reads from the current scope.

**📊 Quick comparison**
| Context | Normal Read | untracked() Read |
| :--- | :--- | :--- |
| `computed()` | Establishes dependency edge | Reads value without edge |
| `effect()` | Re-runs on signal change | Ignores signal change |

**🔬 Under the hood (optional)**
untracked temporarily sets the active reactive node context to null, reads the signal value, and restores the prior reactive context.

---

## Q22: Explain Deferrable Views (@defer) and their trigger conditions.
*Commonly asked at: Capgemini, Infosys, Deloitte, TCS*

**⚡ One-line answer**
**@defer** means a declarative template block that lazily loads component bundles based on specific trigger conditions.

**🗣️ Spoken answer (30–45 seconds)**
**@defer** lets you lazy-load heavy parts of a template right inside HTML instead of loading them upfront. It waits to download a component until a trigger fires—like **on viewport** (when it scrolls onto screen) or **on interaction** (when the user clicks or types). Add `@placeholder` and `@loading` blocks for clean loading states, which cut our initial JS bundle by 35%.

**🎯 Terms the interviewer listens for**
- ⭐ **@defer** — template block enabling declarative code-splitting for components
- ⭐ **on viewport** — loads deferred chunk when placeholder enters viewport
- ⭐ **on interaction** — triggers chunk loading upon user click or focus
- **@placeholder** — markup displayed before deferred loading begins
- **@loading** — template rendered while deferred JavaScript downloads

**🧠 Memory hook**
@defer is ordering dessert only after finishing dinner rather than crowding the table at the start.

**💻 Code**
```typescript
// ❌ Bad: heavy chart bundled into main route chunk
<app-heavy-chart [data]="metrics" />

// ✅ Good: heavy chart loaded when visible
@defer (on viewport) {
  <app-heavy-chart [data]="metrics" />
}
@placeholder {
  <div class="h-40">Loading chart...</div>
}
```

**⚠️ Likely follow-up**
*Question:* Why should you always pair @defer with a @placeholder block when using on viewport?
*Answer:* Without a placeholder, there is no rendered DOM element for the browser's IntersectionObserver to target, so viewport triggers fail to fire.

**📊 Quick comparison**
| Trigger | Condition to Load | Best For |
| :--- | :--- | :--- |
| `on viewport` | Enters browser visible area | Below-the-fold content |
| `on interaction` | Click or keydown on target | Modals, dropdown menus |
| `on hover` | Mouse enters target element | Tooltips, popovers |
| `on idle` | Browser thread becomes idle | Analytics, charts |

**🔬 Under the hood (optional)**
The compiler extracts inner components of @defer blocks into separate dynamic chunks, wiring native browser observers to invoke import().

---

## Q23: How do you implement global error handling in Angular?
*Commonly asked at: TCS, Cognizant, Wipro, Accenture*

**⚡ One-line answer**
**ErrorHandler** means an injectable class that intercepts all unhandled application exceptions for centralized logging and reporting.

**🗣️ Spoken answer (30–45 seconds)**
By default, Angular catches unhandled errors with its built-in **ErrorHandler** and simply prints them to the browser console. To log production crashes centrally, extend `ErrorHandler` and override **handleError()**, then register it in `app.config`. Inside `handleError()`, grab the stack trace and user info and send them via **centralized logging** to Sentry or Datadog. This alerted our on-call engineers immediately whenever client-side promises failed.

**🎯 Terms the interviewer listens for**
- ⭐ **ErrorHandler** — base class intercepting uncaught exceptions across applications
- ⭐ **handleError()** — method invoked when unhandled application errors occur
- ⭐ **Centralized logging** — forwarding captured errors to remote observability platforms
- **`{ provide: ErrorHandler, useClass: AppErrorHandler }`** — provider binding registering custom error handler in `app.config.ts`
- **Zone.js** — catches asynchronous task exceptions and routes to handler

**🧠 Memory hook**
A global ErrorHandler is a central security control room receiving alarms from every sensor across a building.

**💻 Code**
```typescript
// ❌ Bad: scattered try-catch blocks with no central logging
try { doWork(); } catch(e) { console.error(e); }

// ✅ Good: centralized global error handler service
@Injectable()
export class AppErrorHandler implements ErrorHandler {
  handleError(err: unknown): void {
    logToService(err);
  }
}
```

**⚠️ Likely follow-up**
*Question:* Why must you use inject() or an Injector manually inside a custom ErrorHandler?
*Answer:* ErrorHandler is instantiated before standard dependencies; injecting services directly in the constructor can cause circular dependency errors.

**📊 Quick comparison**
| Error Mechanism | Scope | Primary Purpose |
| :--- | :--- | :--- |
| `ErrorHandler` | Entire application | Uncaught crash telemetry |
| `HttpInterceptor` | HTTP network layer | 4xx/5xx network retries |
| `catchError()` | Specific RxJS stream | Local fallback values |

**🔬 Under the hood (optional)**
Zone.js catches errors originating in microtasks or DOM events, routing them through `ApplicationRef` to the registered `ErrorHandler` instance.

---

## Q24: Explain the difference between Renderer2 and direct ElementRef.nativeElement access.
*Commonly asked at: Infosys, Capgemini, Deloitte, TCS*

**⚡ One-line answer**
**Renderer2** means a platform-independent DOM abstraction preventing direct nativeElement access and security vulnerabilities.

**🗣️ Spoken answer (30–45 seconds)**
Touching the DOM directly with **ElementRef** (`nativeElement`) skips Angular sanitization and breaks during **Server-Side Rendering (SSR)** where `document` does not exist. In custom attribute directives, use **Renderer2** (`setStyle`, `removeStyle`, `addClass`)—a safe wrapper that works across browsers, Web Workers, and SSR. Modern Angular prefers simple `host` bindings over manual DOM edits.

**🎯 Terms the interviewer listens for**
- ⭐ **Renderer2** — service providing safe platform-independent DOM manipulation methods
- ⭐ **ElementRef** — wrapper holding a direct reference to nativeElement
- ⭐ **Server-Side Rendering (SSR)** — rendering Angular templates on Node.js servers
- **DomSanitizer** — cleans untrusted dynamic markup to prevent XSS
- **Host binding** — modern declarative alternative to manual DOM manipulation

**🧠 Memory hook**
Renderer2 is a universal remote control operating any TV model; nativeElement is rewiring the circuit board directly by hand.

**💻 Code**
```typescript
@Directive({ selector: '[appHighlight]' })
export class HighlightDirective {
  constructor(private el: ElementRef, private renderer: Renderer2) {}

  // ❌ Bad: direct DOM access breaks SSR compatibility
  badColor = () => { this.el.nativeElement.style.backgroundColor = 'yellow'; };

  // ✅ Good: platform-safe styling via Renderer2
  setColor = () => this.renderer.setStyle(this.el.nativeElement, 'backgroundColor', 'yellow');
}
```

**⚠️ Likely follow-up**
*Question:* What is the modern preferred alternative to using Renderer2 for host element styling?
*Answer:* Use the modern `host` property on the `@Component` decorator or host directives, avoiding programmatic DOM manipulation altogether.

**📊 Quick comparison**
| Approach | SSR Compatible | XSS Safety | Platform Agnostic |
| :--- | :--- | :--- | :--- |
| `Renderer2` | Yes | High | Yes |
| `nativeElement` | No | Low | No |

**🔬 Under the hood (optional)**
On the server, Angular swaps the browser renderer with a DOM emulation engine, so direct browser DOM references crash the process.

---

## Q25: How does Angular protect against Cross-Site Scripting (XSS) and when should you use DomSanitizer?
*Commonly asked at: Accenture, TCS, Cognizant, Persistent*

**⚡ One-line answer**
**Built-in sanitization** means Angular automatically escapes untrusted HTML bindings to block Cross-Site Scripting attacks.

**🗣️ Spoken answer (30–45 seconds)**
Angular gives automatic **XSS protection** by treating all dynamic template text as untrusted. Depending on the **security context**—HTML, styles, or URLs—the compiler strips or escapes dangerous `<script>` tags automatically. When you genuinely need to render trusted SVG icons or HTML, inject **DomSanitizer** and call `bypassSecurityTrustHtml()`—only after validating the markup on the server first. This kept our dynamic icons safe from script injection.

**🎯 Terms the interviewer listens for**
- ⭐ **DomSanitizer** — service bypassing sanitization for verified safe content
- ⭐ **Security context** — classification defining sanitization rules for HTML values
- ⭐ **XSS protection** — framework defense stripping malicious scripts from templates
- **bypassSecurityTrustHtml** — explicitly trusts a sanitized HTML string
- **Interpolation escaping** — encodes raw strings into safe entity representations

**🧠 Memory hook**
Angular sanitization is airport luggage screening; DomSanitizer is issuing an express VIP pass to verified diplomatic cargo.

**💻 Code**
```typescript
// ❌ Bad: rendering raw HTML directly risks injection
<div [innerHTML]="untrustedContent"></div>

// ✅ Good: sanitize through DomSanitizer after verification
readonly safeHtml = computed(() => {
  return this.sanitizer.bypassSecurityTrustHtml(this.content());
});
```

**⚠️ Likely follow-up**
*Question:* What happens if an attacker injects a <script> tag into a regular {{ value }} binding?
*Answer:* Angular treats it as plain text and escapes it into harmless characters like &lt;script&gt;, so the browser never executes it.

**📊 Quick comparison**
| Binding Type | Default Security | Sanitizer Required |
| :--- | :--- | :--- |
| `{{ value }}` | Encoded as plain text | Never |
| `[innerHTML]` | Sanitized by context | Only for custom trusted markup |
| `[src]` | URL sanitized | Only for trusted dynamic URLs |

**🔬 Under the hood (optional)**
Angular's compiler maps bindings to contexts (HTML, STYLE, SCRIPT, URL, RESOURCE_URL), applying regular expression cleaners per context.

---

## Q26: What is Non-Destructive Hydration in modern Angular Server-Side Rendering?
*Commonly asked at: Deloitte, Infosys, Capgemini, TCS*

**⚡ One-line answer**
**Non-destructive hydration** means attaching event listeners to server-rendered DOM nodes without destroying and recreating them.

**🗣️ Spoken answer (30–45 seconds)**
Old Angular SSR threw away the server-rendered HTML and rebuilt the entire page from scratch in the browser, causing ugly **DOM flickering** and wiping out typed form text. Modern Angular uses **non-destructive hydration**, enabled via **provideClientHydration()**. Instead of rebuilding the page, Angular walks the existing server HTML and attaches click and event listeners right in place. This eliminated flicker and boosted Largest Contentful Paint by 40%.

**🎯 Terms the interviewer listens for**
- ⭐ **Non-destructive hydration** — attaches listeners to existing server-rendered DOM
- ⭐ **provideClientHydration()** — configures hydration providers during application bootstrap
- ⭐ **DOM flickering** — visual glitch caused by tearing down markup
- **Server-Side Rendering (SSR)** — generating HTML on the server for faster loading
- **Largest Contentful Paint (LCP)** — core web vital measuring visual load speed

**🧠 Memory hook**
Legacy hydration bulldozed a house to rebuild the same house; non-destructive hydration moves furniture into the existing house.

**💻 Code**
```typescript
// ❌ Bad: manual SSR bootstrap destroying markup
bootstrapApplication(AppComponent, {
  providers: []
});

// ✅ Good: enable non-destructive hydration in application config
bootstrapApplication(AppComponent, {
  providers: [provideClientHydration()]
});
```

**⚠️ Likely follow-up**
*Question:* What causes hydration mismatch errors in the console?
*Answer:* Hydration mismatches occur when client markup diverges from server HTML, commonly due to reading browser-only globals like window or localStorage.

**📊 Quick comparison**
| Hydration Mode | DOM Destruction | Visual Flash | Performance |
| :--- | :--- | :--- | :--- |
| **Legacy SSR** | Complete wipe and redraw | High flicker | Poor LCP |
| **Non-Destructive** | Reuses server DOM nodes | Zero flicker | Optimal LCP |

**🔬 Under the hood (optional)**
The server annotates DOM nodes with hydration IDs. On the client, Angular reconciles template instructions against these IDs.

---

## Q27: What is the difference between take(1), first(), and single() in RxJS?
*Commonly asked at: TCS, Wipro, Cognizant, Accenture*

**⚡ One-line answer**
**take(1)** means emitting the first item and completing, whereas first() and single() enforce strict count errors.

**🗣️ Spoken answer (30–45 seconds)**
These three operators stop after taking items, but handle edge cases differently. **take(1)** emits the first value and completes cleanly—even if the stream ends empty without emitting. **first()** emits the first matching item, yet throws an `EmptyError` if nothing ever arrives. **single()** enforces strictly *one* item, throwing an error if zero or two items emit. Use `take(1)` for safe one-time reads.

**🎯 Terms the interviewer listens for**
- ⭐ **take(1)** — emits first value and completes without empty error
- ⭐ **first()** — emits first matching item but throws EmptyError if empty
- ⭐ **single()** — ensures exactly one item emits, throwing on count violations
- **EmptyError** — exception thrown when expected values fail to emit
- **Predicate function** — filter callback evaluating whether items match criteria

**🧠 Memory hook**
take(1) takes the first bus leaving; first() demands at least one bus runs; single() insists only one bus exists on the route.

**💻 Code**
```typescript
// ❌ single() throws if stream emits 0 OR >1 items; first() throws EmptyError if 0 items
items$.pipe(single()).subscribe();
items$.pipe(first(x => x.active)).subscribe();

// ✅ Good: take(1) safely takes first item and completes even if stream is empty
items$.pipe(take(1)).subscribe();
```

**⚠️ Likely follow-up**
*Question:* When would you choose first() over take(1)?
*Answer:* Use first() when an empty stream represents an illegal application state that should fail loudly and trigger error boundaries.

**📊 Quick comparison**
| Operator | Zero Items | One Item | Multiple Items |
| :--- | :--- | :--- | :--- |
| `take(1)` | Completes | Emits & completes | Emits first & completes |
| `first()` | Throws `EmptyError` | Emits & completes | Emits first & completes |
| `single()` | Throws `EmptyError` | Emits & completes | Throws error |

**🔬 Under the hood (optional)**
take(1) decrements an internal counter and unsubscribes from the source observable synchronously upon receiving its first item.

---

## Q28: Explain host property bindings vs @HostBinding and @HostListener.
*Commonly asked at: Capgemini, Infosys, Deloitte, Cognizant*

**⚡ One-line answer**
**Host property** means component decorator metadata configuring host element bindings without legacy decorator boilerplate.

**🗣️ Spoken answer (30–45 seconds)**
Components often need to set CSS classes or listen for clicks on their outer wrapper element. Older Angular used **@HostBinding** and **@HostListener** decorators on class fields and methods. Modern Angular recommends putting them inside the `@Component` **host property** object instead (`host: { '[class.active]': 'isActive()', '(click)': 'onTap()' }`). This removes decorator boilerplate, runs faster, and keeps our directives cleaner.

**🎯 Terms the interviewer listens for**
- ⭐ **host property** — decorator metadata object defining host bindings and listeners
- ⭐ **@HostBinding** — legacy decorator binding host attributes to class fields
- ⭐ **@HostListener** — legacy decorator binding host DOM events to methods
- **Host element** — the DOM container enclosing the component template
- **Host directives** — composes reusable behaviors onto host component elements

**🧠 Memory hook**
The host property is a component's nameplate on its front door, declaring rules clearly in one visible place.

**💻 Code**
```typescript
// ❌ Bad: scattered legacy decorators bloating class
@HostBinding('class.active') isActive = true;
@HostListener('click') onClick() {}

// ✅ Good: clean centralized host metadata property
@Component({
  host: {
    '[class.active]': 'isActive()',
    '(click)': 'onClick()'
  }
})
export class ModernCardComponent {}
```

**⚠️ Likely follow-up**
*Question:* Can you use signal expressions inside the host metadata property?
*Answer:* Yes. Angular evaluates signal calls like `'[class.active]': 'isActive()'` reactively, updating host element classes automatically.

**📊 Quick comparison**
| Approach | Syntax Location | Class Clutter |
| :--- | :--- | :--- |
| **host property** | Inside decorator metadata | Zero extra fields |
| **@HostBinding** | Decorator on class properties | High class boilerplate |
| **@HostListener** | Decorator on class methods | Method wrapper bloat |

**🔬 Under the hood (optional)**
The compiler parses the host metadata object into instruction nodes, applying updates during the component's host binding execution phase.

---

## Q29: What are component input transforms like booleanAttribute and numberAttribute?
*Commonly asked at: TCS, Accenture, Wipro, HCL*

**⚡ One-line answer**
**Input transforms** means built-in coercion functions parsing raw HTML attribute strings into booleans or numbers automatically.

**🗣️ Spoken answer (30–45 seconds)**
When someone writes `<app-btn disabled>` in HTML without brackets, the browser passes an empty string `""`, not a boolean `true`. Previously, developers wrote clunky getter/setter boilerplate to convert it. Now Angular gives you an **input transform** option (`transform: booleanAttribute` or **numberAttribute**). **booleanAttribute** converts HTML presence flags into real booleans automatically, deleting dozens of lines of manual parsing boilerplate across our button components.

**🎯 Terms the interviewer listens for**
- ⭐ **booleanAttribute** — coerces attribute presence or string values to booleans
- ⭐ **numberAttribute** — coerces string attribute inputs into numeric values
- ⭐ **Input transform** — function converting raw template bindings before signal assignment
- **Coercion boilerplate** — verbose getters and setters written for type parsing
- **HTML attribute binding** — passing unbracketed string values into component inputs

**🧠 Memory hook**
An input transform is a universal electrical adapter converting foreign wall plug voltages automatically into your device's voltage.

**💻 Code**
```typescript
// ❌ Bad: verbose getter/setter for boolean coercion
private _disabled = false;
@Input() set disabled(v: any) {
  this._disabled = v === '' || !!v;
}

// ✅ Good: built-in transform on modern signal input
readonly disabled = input(false, {
  transform: booleanAttribute
});
```

**⚠️ Likely follow-up**
*Question:* What does booleanAttribute('') return when passing an empty attribute flag?
*Answer:* It returns true, adhering to standard HTML boolean attribute semantics where the mere presence of an attribute implies true.

**📊 Quick comparison**
| Transform Function | Input Value `""` | Input Value `"123"` | Fallback on NaN |
| :--- | :--- | :--- | :--- |
| `booleanAttribute` | `true` | `true` | N/A |
| `numberAttribute` | `NaN` | `123` | Configurable fallback |

**🔬 Under the hood (optional)**
Transforms execute during property binding evaluation, converting raw attribute values before storing them in the signal node.

---

## Q30: Why is shareReplay(1) dangerous without refCount true?
*Commonly asked at: Cognizant, Infosys, Deloitte, TCS*

**⚡ One-line answer**
**shareReplay(1)** means multicasting and caching streams, but without refCount true it retains subscriptions forever, leaking memory.

**🗣️ Spoken answer (30–45 seconds)**
**shareReplay(1)** shares one HTTP call across multiple subscribers and caches the latest result for latecomers. However, without **refCount: true**, it causes **subscription retention**—keeping the upstream stream alive in memory forever even after every component closes! Adding `refCount: true` tells RxJS to unsubscribe from the source as soon as the subscriber count drops to zero, fixing silent memory leaks cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **shareReplay(1)** — multicasts and caches latest emissions for late subscribers
- ⭐ **refCount: true** — unsubscribes from source when all active subscribers disconnect
- ⭐ **Subscription retention** — keeping upstream observable streams active indefinitely in memory
- **Multicast stream** — shares a single execution among multiple downstream observers
- **Memory leak** — unreleased resource references preventing garbage collection cleanup

**🧠 Memory hook**
shareReplay without refCount is leaving the garden hose running full blast after everyone has finished watering their plants.

**💻 Code**
```typescript
// ❌ Bad: source connection never disconnects after teardown
readonly config$ = this.http.get('/config').pipe(
  shareReplay(1)
);

// ✅ Good: refCount cleans up source when subscribers drop
readonly config$ = this.http.get('/config').pipe(
  shareReplay({ bufferSize: 1, refCount: true })
);
```

**⚠️ Likely follow-up**
*Question:* Why does shareReplay default to refCount false?
*Answer:* It was designed for singleton services where requests should execute exactly once per application lifetime and never re-fetch on component re-mounts.

**📊 Quick comparison**
| Configuration | Unsubscribes on Zero Consumers | Re-Executes on New Consumer |
| :--- | :--- | :--- |
| `shareReplay(1)` | No (Permanent leak risk) | Never (Caches forever) |
| `{ refCount: true }` | Yes (Cleans up source) | Yes (Re-subscribes) |

**🔬 Under the hood (optional)**
When refCount is true, an internal subscriber reference counter tracks active observers, triggering source disposal when the count reaches zero.

---

## Summary Cheatsheet: Modern Angular Anti-Pattern vs Clean Pattern

| Scenario | ❌ Anti-Pattern | ✅ Modern Senior Clean Pattern |
| :--- | :--- | :--- |
| **State management** | BehaviorSubject with manual unsubscriptions | Signal state with `computed` derivations |
| **Component dependencies** | Monolithic `SharedModule` dumping ground | Standalone components with explicit `imports` |
| **Template control flow** | `*ngIf`, `*ngFor` with `trackBy` class methods | `@if`, `@for (...; track id)`, `@defer` |
| **Component communication** | `@Input()` with `ngOnChanges` dirty checking | `input()`, `output()`, and `model()` signals |
| **DOM queries** | `@ViewChild` with static flag ambiguities | Modern `viewChild()` and `contentChild()` signals |
| **Stream cancellation** | Nested subscriptions without teardown | `takeUntilDestroyed()` or `toSignal()` |
| **HTTP Interceptors** | Class-based `HTTP_INTERCEPTORS` multi-token | Composable functional `HttpInterceptorFn` |
| **Route Guards** | Class-based `CanActivate` interfaces | Lightweight functional `CanActivateFn` with `UrlTree` |
