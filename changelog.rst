.. default-role:: obj

latest
------

Yet to be versioned and released. Only available from *dev* branch until then.

.. rubric:: General

* drop support for Python versions earlier than 3.11 (this does not mean
  the package will not work for earlier versions, but the package is not
  tested against versions earlier than 3.11)

.. rubric:: API changes

* add optional parameter *ties_rank_method* to `evaluator` in order to
  choose which ranking method to use for ties, only relevant for `kgenp`
  so far **[maintain backwards compatibility]**
  (`#8 <https://github.com/ThibHlln/hydroeval/pull/8>`_)

.. rubric:: Tests

* add explicit failing exit code to test suite to let GitHub Actions workflow
  know not all tests succeeded

v0.1.0
------

Released on 2021-04-22.

.. rubric:: General

* drop support for Python 2.7.x

.. rubric:: Bug fixes

* honour epsilon value of 0 for logarithm and reciprocal transform
  functions, which was not the case before since 0 was behaving the same
  way as not setting an epsilon value (or setting it to `None`), i.e.
  the default value of 1% of the evaluation series mean was applied
  **[break backwards compatibility]**
  (`#7 <https://github.com/ThibHlln/hydroeval/pull/7>`_)

.. rubric:: API changes

* `evaluator` now supports any array-like object, e.g. `numpy.array`, `list`
* rename `evaluator`'s parameter from *simulation_s* to *simulations*
  **[break backwards compatibility]**

.. rubric:: Tests

* add `unittest` test suite to check that new commits do not change results
* add `doctest` tests to check that the API as presented in the docs is working
* add GitHub workflow to run tests

.. rubric:: Documentation

* add a documentation website generated with `sphinx`

v0.0.3
------

Released on 2019-09-08.

.. rubric:: Bug fixes

* add relative imports for non-parametric KGE

.. rubric:: Documentation

* update the tutorial notebook to correct typos

v0.0.2
------

Released on 2018-11-29.

* redefine *axis=0* as default array orientation
* add non-parametric version of KGE
* correct mistake in bounded original and modified KGE

v0.0.1
------

Released on 2018-10-26.

* first release