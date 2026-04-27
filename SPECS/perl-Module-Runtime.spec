Name:           perl-Module-Runtime
Version:        0.016
Release:        1%{?dist}
Summary:        Utilities for runtime module loading
Summary(ru):    Утилиты для динамической загрузки Perl-модулей во время выполнения
License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Module::Runtime
Source0:        https://cpan.metacpan.org/authors/id/Z/ZE/ZEFRAM/Module-Runtime-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl

%description
Module::Runtime provides utilities for dynamic loading of Perl modules at
runtime. It helps validate module names, load modules by name, and supports
building flexible, modular applications that select components dynamically.

%description -l ru
Module::Runtime предоставляет утилиты для динамической загрузки Perl-модулей во
время выполнения программы. Он помогает безопасно работать с именами модулей и
загружать их по имени, что полезно при создании гибких и модульных приложений,
которые выбирают компоненты динамически.

%prep
%setup -q -n Module-Runtime-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%check
%{__make} test

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%files -f %{name}.files
%doc Changes


%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.016-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
