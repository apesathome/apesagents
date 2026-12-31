# Languages

One section per language. Each says where the version is declared, how to
check what is installed, how to show deprecation warnings, and what tends to
break between versions. The lists are a starting point for reading the
release notes' themes, not complete: when a step crosses a version not
listed, think through that version's removals and changed defaults too.

Rules marked *(verify)* are less certain. Confirm them on the real code
(a failing test, a warning) before relying on them, and record the outcome
as a candidate finding.

For a language with no section here, use the same headings: find the version
declarations, the warning switches, and the removals and changed defaults
between the two versions, and add a candidate finding so the section gets
written.

### Python

- **Declared in**: `pyproject.toml` (`requires-python`, and `target-version`
  in tool settings such as ruff or black), `setup.py` / `setup.cfg`
  (`python_requires`, classifiers), `.python-version`, `runtime.txt`,
  `Pipfile` (`python_version`), `tox.ini`, shebang lines, Dockerfiles, CI.
- **Installed**: `python --version`, `python3 --version`; on Windows
  `py --list`.
- **Warnings**: `python -X dev` or `python -W error::DeprecationWarning`;
  pytest `-W error::DeprecationWarning`. DeprecationWarning is hidden by
  default outside `__main__`, so old code can be full of them unseen.
- **Tests**: pytest if present, otherwise unittest.
- **2 to 3** (a large step, often several tasks):
  - `str` vs `bytes` everywhere text meets files, sockets or subprocesses.
    `open()` in text mode decodes with the locale encoding unless
    `encoding=` is given.
  - `/` is true division (`//` for the old integer result).
  - `round()` rounds halves to even (Python 2 rounded away from zero).
  - `map`, `filter`, `zip`, `dict.keys()` return iterators and views.
  - Sorting mixed types raises TypeError; `cmp` and `__cmp__` are gone.
  - Renamed modules (`urllib2`, `ConfigParser`, `Queue` ...), `print`,
    `except E, e`, implicit relative imports, `long`, `xrange`,
    `raw_input`, `0777` octal literals.
- **Removed in 3.x**:
  - 3.10: the `collections` aliases for the abstract base classes
    (`collections.Mapping` → `collections.abc.Mapping`).
  - 3.11: `asyncio.coroutine`, `binhex`.
  - 3.12: `distutils`, `imp`, `asynchat`, `asyncore`, `smtpd`; the unittest
    aliases (`assertEquals` ...); `configparser.SafeConfigParser`. New
    virtual environments no longer contain setuptools.
  - 3.13: `cgi`, `cgitb`, `crypt`, `telnetlib`, `nntplib`, `pipes`,
    `imghdr`, `mailcap`, `uu`, `xdrlib`, `audioop`, `aifc`, `chunk`,
    `sndhdr`, `sunau`, `msilib`, `nis`, `spwd`, `ossaudiodev`, and
    `lib2to3`.
  - 3.14: `asyncio.get_event_loop()` raises when there is no running or set
    loop; annotations are evaluated lazily, which matters for code that reads
    `__annotations__` *(verify)*.
- **Changed defaults**: dict order is insertion order from 3.7; string
  hashing is randomized, so set iteration order differs between runs;
  `datetime.utcnow()` is deprecated from 3.12 (do not replace it with an
  aware datetime unless the behaviour stays the same).
- **Dependencies**: old pinned packages often have no wheels for a newer
  Python and try to compile from source; pick the lowest release that has
  them.

### JavaScript and TypeScript (Node.js)

- **Declared in**: `package.json` (`engines.node`, `volta`), `.nvmrc`,
  `.node-version`, `.tool-versions`, Dockerfiles, CI. TypeScript: the
  `typescript` version in `package.json`, `target` and `lib` in
  `tsconfig.json`.
- **Installed**: `node --version`, `npm --version`.
- **Warnings**: `node --trace-deprecation` (or `--throw-deprecation` in
  tests).
- **Tests**: the `test` script in `package.json`; without one, `node --test`
  (built in).
- **Breaking between versions**:
  - 15: an unhandled promise rejection ends the process instead of logging a
    warning.
  - 17: OpenSSL 3. Old algorithms and short keys are refused, and old
    webpack (4) fails with `ERR_OSSL_EVP_UNSUPPORTED`.
    `--openssl-legacy-provider` hides that and is not a fix.
  - 17: `localhost` may resolve to `::1` first, so connections to a server
    listening only on `127.0.0.1` fail.
  - 18: global `fetch`, which can clash with polyfills.
  - Native addons (`node-sass`, `bcrypt`, `sqlite3`, anything built with
    node-gyp) need a release built for the new major version.
  - Newer major releases of many packages are ESM-only (`chalk` 5,
    `node-fetch` 3 ...). For CommonJS code, stay on the last CommonJS
    release unless moving to ESM is planned as its own step.
  - A newer npm installs peer dependencies automatically and rewrites the
    lockfile format, which can cause `ERESOLVE` errors and a large lockfile
    diff. Keep that change in its own commit.

### Java

- **Declared in**: `pom.xml` (`maven.compiler.release`, `source` and
  `target`, a `java.version` property, the compiler and enforcer plugins),
  `build.gradle(.kts)` (`sourceCompatibility`, `toolchain`),
  `.mvn/wrapper/maven-wrapper.properties` and
  `gradle/wrapper/gradle-wrapper.properties` (build tool version),
  `.java-version`, `.sdkmanrc`, start scripts (`JAVA_HOME`, JVM options),
  Dockerfiles, CI.
- **Installed**: `java -version`, `javac -version`, `mvn -v`,
  `./gradlew --version`.
- **Warnings and checks** (all offline, shipped with the JDK):
  `javac -Xlint:deprecation,removal`; `jdeps --jdk-internals <jar>` lists use
  of JDK internals; `jdeprscan --release <target> <jar>` lists deprecated
  and removed APIs used.
- **Tests**: JUnit.
- **Breaking between versions**:
  - 9: the module system encapsulates JDK internals (denied by default from
    16; `--illegal-access` gone in 17). The version string changed from
    `1.8.0_x` to `9`, breaking code that parses it. Locale data now comes
    from CLDR, which changes some date and number formats.
  - 11: Java EE and CORBA modules removed from the JDK: JAXB
    (`javax.xml.bind`), JAX-WS (`javax.xml.ws`), `javax.activation`,
    `javax.annotation`. They come back as dependencies. JavaFX is no longer
    bundled.
  - 15: Nashorn (the JavaScript engine) removed.
  - 18: UTF-8 is the default charset. On Windows, files read or written
    without an explicit charset change behaviour.
  - 20: `Thread.stop` throws; CLDR 42 puts a narrow no-break space before
    AM/PM in English time formats *(verify)*.
  - 24: the Security Manager cannot be enabled *(verify)*.
  - Tools that read bytecode (Lombok, Mockito and ByteBuddy, ASM, Jacoco,
    older Gradle) need versions that know the new class file version
    ("Unsupported class file major version").
  - `javax.*` → `jakarta.*` belongs to Jakarta EE 9 (Spring Boot 3, Tomcat
    10), not to the JDK. It is needed only when that framework or server is
    upgraded too, and is then its own step.

### C#, VB.NET and .NET

- **Declared in**: `*.csproj` / `*.vbproj` (`TargetFramework(s)` such as
  `net48` or `net8.0`; old-style projects use `TargetFrameworkVersion`
  `v4.x`), `packages.config` (old NuGet), `global.json` (SDK),
  `Directory.Build.props`, `app.config` / `web.config` (`supportedRuntime`,
  `httpRuntime targetFramework`), `LangVersion`.
- **Installed**: `dotnet --list-sdks`, `dotnet --list-runtimes`. The .NET
  Framework version is the `Release` value under
  `HKLM\SOFTWARE\Microsoft\NET Framework Setup\NDP\v4\Full`.
- **Warnings**: build warnings, including the `SYSLIB` obsoletion warnings;
  build once with warnings shown in full before starting.
- **Tests**: the existing xUnit, NUnit or MSTest project; `dotnet test`.
- **.NET Framework to .NET (5 and later)** is a migration, not a version
  bump:
  - The project file becomes SDK-style and `packages.config` becomes
    `PackageReference`.
  - Not available: ASP.NET Web Forms and `System.Web` (an MVC 5 or Web
    Forms site needs its web layer rewritten for ASP.NET Core: not a pure
    upgrade), WCF server (CoreWCF is a separate project), .NET Remoting,
    extra AppDomains, Code Access Security, Workflow Foundation.
  - `app.config` settings can still be read with the
    `System.Configuration.ConfigurationManager` package.
  - WinForms, WPF and the registry need a `-windows` target framework.
  - `Process.Start` with a file or URL needs `UseShellExecute = true`, which
    was the default in .NET Framework.
  - `Encoding.Default` is UTF-8 instead of the ANSI code page, and code pages
    such as 1252 need `CodePagesEncodingProvider` registered.
  - Globalization uses ICU instead of NLS, so culture-sensitive
    `IndexOf`, `StartsWith` and `Compare` can return different results for
    some strings. Use an ordinal comparison where the old result must hold,
    and test with real data.
  - `BinaryFormatter` is obsolete and throws from .NET 9 on; it is also a
    security risk.
- **Between modern .NET versions**: fewer changes; the breaking changes are
  listed per version in the documentation. Container images from .NET 8 on
  run as a non-root user and listen on port 8080 *(verify)*.

### PHP

- **Declared in**: `composer.json` (`require.php`, `config.platform.php`),
  `.php-version`, Dockerfiles, web server and PHP-FPM configuration.
- **Installed**: `php -v`, `php -m` (extensions), `composer --version`.
- **Warnings**: run the tests with `error_reporting(E_ALL)` and log
  `E_DEPRECATED`.
- **Tests**: PHPUnit.
- **Breaking between versions**:
  - 7.0: `mysql_*` removed (moving to mysqli or PDO is a real code change),
    `ereg*` removed; many fatal errors become `Error` exceptions.
  - 7.2: `mcrypt` removed (code that encrypts with it must change, which is
    also a security step).
  - 8.0: `0 == "abc"` is now false (non-numeric strings are no longer
    compared as 0). `each()` and `create_function()` removed. Many internal
    functions throw `TypeError` or `ValueError` where they used to warn and
    return null. `@` no longer hides fatal errors. Sorting is stable.
  - 8.1: passing null to a non-nullable parameter of an internal function
    (`strlen(null)`, `trim(null)`) is deprecated. Common in old code.
  - 8.2: dynamic properties deprecated, `"${var}"` interpolation deprecated,
    `utf8_encode` / `utf8_decode` deprecated.
  - 8.4: implicitly nullable parameters (`Type $x = null`) deprecated
    *(verify)*.

### Ruby

- **Declared in**: `.ruby-version`, `Gemfile` (`ruby`), `Gemfile.lock`
  (`RUBY VERSION`, `BUNDLED WITH`), `.tool-versions`, Dockerfiles.
- **Installed**: `ruby -v`, `bundle -v`.
- **Warnings**: `ruby -W:deprecated` (deprecation warnings are off by
  default from 2.7.2).
- **Tests**: the existing RSpec or Minitest suite.
- **Breaking between versions**:
  - 3.0: keyword arguments are separated from positional hashes. The largest
    change for old code.
  - 3.1: Psych 4, so `YAML.load` behaves like `safe_load` and refuses
    aliases and arbitrary objects.
  - 3.2: `File.exists?` and `Dir.exists?` removed.
  - 3.4: several default gems become bundled gems and must be in the
    Gemfile (`base64`, `bigdecimal`, `csv`, `observer`, `getoptlong` ...)
    *(verify)*.
  - Rails versions support a limited range of Ruby versions; an old Rails
    often has to move in the same plan, as its own steps.

### Go

- **Declared in**: `go.mod` (`go` and `toolchain` lines), Dockerfiles, CI.
- **Installed**: `go version`.
- **Warnings**: `go vet ./...`.
- **Tests**: `go test ./...`.
- **Breaking between versions**: the Go 1 compatibility promise keeps most
  code working, but raising the `go` line in go.mod changes semantics:
  - 1.22: each loop iteration gets its own loop variable. This fixes most
    code, but changes code that relied on the shared variable.
  - Behaviour behind `GODEBUG` settings (TLS and X.509 defaults, among
    others) follows the `go` line; a `godebug` line in go.mod can keep the
    old behaviour while a change is investigated *(verify)*.
  - Projects without go.mod (GOPATH mode) must become modules first.

### Rust

- **Declared in**: `Cargo.toml` (`edition`, `rust-version`),
  `rust-toolchain.toml`.
- **Installed**: `rustc --version`, `cargo --version`.
- **Breaking between versions**: a newer compiler rarely breaks code; an
  edition change does, and `cargo fix --edition` does most of it. Keep a
  compiler upgrade and an edition change in separate steps. Dependencies
  declare their own minimum Rust version.

### C and C++

- **Declared in**: `CMakeLists.txt` (`CMAKE_C_STANDARD`,
  `CMAKE_CXX_STANDARD`, `cmake_minimum_required`), Makefiles (`-std=`),
  Visual Studio projects (`PlatformToolset`, `LanguageStandard`), the
  compiler named in CI and Dockerfiles.
- **Installed**: `gcc --version`, `clang --version`, `cmake --version`;
  `cl` prints its version.
- **Warnings**: `-Wall -Wextra -Wdeprecated`. Run the safety net once with
  `-fsanitize=address,undefined`: newer optimizers turn undefined behaviour
  that used to work into different results.
- **Breaking between versions**:
  - C++17 removes `std::auto_ptr`, `std::random_shuffle`, `register`,
    dynamic exception specifications and trigraphs.
  - Newer standard libraries no longer include headers transitively, so
    missing `#include <cstdint>` and the like become errors.
  - GCC 14 makes implicit function declarations, implicit `int` and
    incompatible pointer types errors in C.
  - Raising the language standard changes semantics on its own; do it as a
    separate step from the compiler upgrade.

### R

- **Declared in**: `DESCRIPTION` (`Depends: R (>= ...)`), `renv.lock`
  (`R.Version`), Dockerfiles (`rocker/r-ver:...`).
- **Installed**: `R --version`.
- **Tests**: testthat.
- **Breaking between versions**:
  - 3.6: the default `sample()` method changed, so results after
    `set.seed()` differ. Reproducing old random results needs
    `RNGkind(sample.kind = "Rounding")`.
  - 4.0: `stringsAsFactors = FALSE` by default; a matrix has class
    `c("matrix", "array")`, so `class(x) == "matrix"` breaks.
  - 4.2: `if()` and `while()` with a condition of length > 1 is an error.
  - 4.3: `&&` and `||` with an argument of length > 1 is an error.
  - Packages must be reinstalled for each new minor version, and old
    versions pinned in `renv.lock` may not build on the new R.
